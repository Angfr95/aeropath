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
                  'learning_objective': 'Suivre les échanges d’énergie dans une turbine, vérifier un bilan de '
                                        'puissance et reconnaître un démarrage anormal, un pompage ou une '
                                        'extinction.',
                  'learning_objective_en': 'Follow the energy transfers in a turbine engine, check a power '
                                           'balance and recognise an abnormal start, a surge or a flame-out.',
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
                                   'title': 'La turbine fait tourner le compresseur',
                                   'title_en': 'The turbine drives the compressor',
                                   'subtitle': 'Les gaz vont vers l’arrière ; l’arbre ramène le travail vers '
                                               'l’avant.',
                                   'subtitle_en': 'The gases go aft; the shaft brings the work forward.',
                                   'alt': 'Coupe d’un réacteur à double flux : soufflante, compresseur, '
                                          'chambre de combustion, turbine, tuyère. L’arbre, en vert, transmet '
                                          'le travail de la turbine vers le compresseur et la soufflante. '
                                          'Compresseur : Pt et Tt montent ; combustion : Tt monte ; turbine : '
                                          'Pt et Tt baissent ; tuyère : la vitesse monte.',
                                   'alt_en': 'Section of a turbofan: fan, compressor, combustion chamber, '
                                             'turbine, nozzle. The shaft, in green, carries the work of the '
                                             'turbine to the compressor and the fan. Compressor: Pt and Tt '
                                             'rise; combustion: Tt rises; turbine: Pt and Tt fall; nozzle: '
                                             'speed rises.'}},
     'concepts': [{'concept_id': 'ATPL_021_001_C01',
                   'title': 'Suivre le flux gazeux',
                   'title_en': 'Follow the gas path',
                   'content': 'Dans le cœur d’une turbine, l’air passe par compression, combustion, détente dans '
                              'la turbine puis échappement. Le compresseur élève la pression et demande de la '
                              'puissance mécanique ; la turbine extrait de l’énergie des gaz pour entraîner le '
                              'compresseur et, selon le moteur, une soufflante ou une hélice. Dans le cycle '
                              'idéal de Brayton, la chaleur est apportée à pression constante : contrairement à '
                              'un moteur à pistons, la combustion ne fait pas monter la pression. Une chambre de '
                              'combustion réelle en perd même un peu.\n'
                              '\n'
                              '### Relier pression, chaleur et travail\n'
                              'Le flux de gaz et le transfert mécanique suivent deux chemins : les gaz '
                              'traversent les organes ; l’arbre transmet du travail de la turbine au '
                              'compresseur. Dans un modèle adiabatique, le compresseur reçoit du travail et '
                              'augmente la température totale Tt ; la turbine fournit du travail et diminue Tt. '
                              'La combustion ajoute de l’énergie thermique ; elle n’entraîne pas directement un '
                              'arbre. La tuyère transforme une partie de l’énergie du gaz en vitesse, sans '
                              'fournir de travail à un arbre : Tt y reste presque constante. Pt et Tt désignent '
                              'ici les grandeurs totales ; une baisse de pression statique liée à une '
                              'accélération ne doit pas être confondue avec une perte de pression totale.\n'
                              '\n'
                              '**Exemple guidé :** un compresseur adiabatique reçoit un débit de 12 kg/s à Tt = '
                              '320 K et le délivre à 530 K. Avec cp constant fourni de 1 kJ/(kg·K), travail '
                              'spécifique reçu = cp × (530 − 320) = 210 kJ/kg ; puissance reçue = 12 × 210 = 2 '
                              '520 kW. Contrôle d’unité : kg/s × kJ/kg = kJ/s = kW. Cette énergie vient de '
                              'l’arbre, pas d’une combustion dans le compresseur. Dans un modèle de turbine '
                              'adiabatique, cp × (Tt entrée − Tt sortie) représente au contraire le travail '
                              'spécifique extrait. Un calcul réel tient aussi compte du cp exact, des débits de '
                              'gaz, des prélèvements d’air et des pertes.\n'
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
                                 'on engine type, a fan or propeller. In the ideal Brayton cycle, heat is added '
                                 'at constant pressure: unlike in a piston engine, combustion does not raise the '
                                 'pressure. A real combustor even loses a little.\n'
                                 '\n'
                                 '### Connect pressure, heat and work\n'
                                 'Gas flow and mechanical power follow different paths: gas passes through '
                                 'components; the shaft transfers work from turbine to compressor. In an '
                                 'adiabatic model, the compressor receives work and raises total temperature Tt; '
                                 'the turbine delivers work and lowers Tt. Combustion adds thermal energy; it '
                                 'does not directly drive a shaft. The nozzle converts part of the gas energy '
                                 'into velocity without delivering work to a shaft: Tt stays almost constant '
                                 'there. Pt and Tt denote total quantities here; falling static pressure during '
                                 'acceleration must not be confused with total-pressure loss.\n'
                                 '\n'
                                 '**Guided example:** an adiabatic compressor receives 12 kg/s at Tt = 320 K and '
                                 'delivers it at 530 K. With supplied constant cp = 1 kJ/(kg·K), specific work '
                                 'input = cp × (530 − 320) = 210 kJ/kg; power input = 12 × 210 = 2,520 kW. Unit '
                                 'check: kg/s × kJ/kg = kJ/s = kW. This energy comes from the shaft, not '
                                 'combustion inside the compressor. For an adiabatic turbine model, cp × (inlet '
                                 'Tt − outlet Tt) instead represents specific work extracted. A real calculation '
                                 'also takes account of the exact cp, the gas flows, the air bleeds and the '
                                 'losses.\n'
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
                              'l’hélice. Les corps basse et haute pression tournent à des vitesses différentes. '
                              'Sur un moteur à double corps, N1 est le régime du corps basse pression, celui de '
                              'la soufflante, et N2 celui du corps haute pression. Sur un triple corps, N2 est '
                              'le corps intermédiaire et N3 le corps haute pression.\n'
                              '\n'
                              '### Ne pas confondre débit, puissance et régime\n'
                              'Débit total = débit du cœur + débit secondaire ; la fraction secondaire est débit '
                              'secondaire / débit total, distincte du taux de dilution. Un grand débit '
                              'secondaire ne donne pas à lui seul sa fraction de poussée : les variations de '
                              'vitesse et les termes de pression comptent aussi. Sur un turbopropulseur à '
                              'turbine libre, le générateur de gaz alimente une turbine de puissance '
                              'mécaniquement indépendante de son arbre ; celle-ci entraîne l’hélice par un '
                              'réducteur. Seuls les gaz relient les deux : l’hélice peut tourner à un autre '
                              'régime que le compresseur, ou même être bloquée par un frein au parking, moteur '
                              'tournant.\n'
                              '\n'
                              'Un affichage en pourcentage doit être rapporté à sa propre référence : N = '
                              'pourcentage × régime de référence / 100. Deux valeurs N1/N2 égales en pourcentage '
                              'ne prouvent pas une égalité en tours par minute. La référence et l’organe associé '
                              'dépendent du moteur.',
                   'content_en': 'A turbojet mainly uses its jet for thrust. A turbofan passes part of the '
                                 'airflow around the core; bypass ratio is bypass flow / core flow. Example: 800 '
                                 'kg/s around the core and 100 kg/s through it give 8. A turboprop obtains most '
                                 'propulsion from its propeller. The low- and high-pressure spools turn at '
                                 'different speeds. On a two-spool engine, N1 is the speed of the low-pressure '
                                 'spool, the one with the fan, and N2 that of the high-pressure spool. On a '
                                 'three-spool engine, N2 is the intermediate-pressure spool and N3 the '
                                 'high-pressure spool.\n'
                                 '\n'
                                 '### Separate flow, power and rotational speed\n'
                                 'Total flow = core flow + bypass flow; bypass fraction is bypass flow / total '
                                 'flow, distinct from bypass ratio. A large bypass flow does not alone establish '
                                 'its share of thrust: velocity changes and pressure terms also matter. In a '
                                 'free-turbine turboprop, the gas generator supplies a power turbine '
                                 'mechanically independent of its shaft; the power turbine drives the propeller '
                                 'through a reduction gearbox. Only the gas links the two: the propeller can '
                                 'turn at a different speed from the compressor, or even be held by a brake on '
                                 'the stand with the engine running.\n'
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
                              'insuffisante, le régime restant sous le ralenti autonome attendu. Si l’allumage '
                              'ne vient pas alors que le carburant est ouvert (wet start), du carburant non '
                              'brûlé s’accumule ; s’il s’enflamme trop tard, il peut provoquer un feu dans la '
                              'tuyère (tailpipe fire). Les limites, les délais et la conduite à tenir sont '
                              'propres à chaque moteur : ils sont dans son manuel.\n'
                              '\n'
                              '### Lire une séquence plutôt qu’un instant\n'
                              'Le démarreur amorce la rotation et donc le débit d’air nécessaire. Après '
                              'allumage, l’énergie ajoutée doit permettre à la turbine d’entraîner les charges '
                              'et d’accélérer jusqu’au régime attendu. Une température sous son plafond ne '
                              'prouve pas que l’accélération est suffisante. Inversement, une accélération '
                              'visible n’annule pas un dépassement de température. Notez l’heure d’ouverture du '
                              'carburant, l’allumage et les régimes successifs, puis comparez-les aux limites du '
                              'manuel. Un hot start et un hung start peuvent se produire ensemble.\n'
                              '\n'
                              'Exemple : le moteur est allumé et la température reste sous sa limite, mais le '
                              'régime plafonne sous le ralenti au-delà du délai prévu. C’est un hung start '
                              'malgré une température correcte : on applique la procédure du manuel. Ces '
                              'lectures ne disent pas si la cause est l’alimentation du démarreur, le débit '
                              'd’air ou la régulation du carburant. Les limites chiffrées des questions servent '
                              'à s’entraîner : ce ne sont pas celles de votre avion.',
                   'content_en': 'Monitor the manual’s sequence and limits: rotation, ignition, temperature, '
                                 'acceleration and oil pressure. A hot start involves excessive starting '
                                 'temperature; a hung start involves insufficient acceleration, with speed '
                                 'remaining below expected self-sustaining idle. If light-up does not occur '
                                 'although the fuel is on (wet start), unburned fuel accumulates; if it ignites '
                                 'too late, it can cause a fire in the jet pipe (tailpipe fire). Limits, timings '
                                 'and abort actions are specific to each engine: they are in its manual.\n'
                                 '\n'
                                 '### Read a sequence rather than a snapshot\n'
                                 'The starter establishes rotation and the airflow needed. After light-up, added '
                                 'energy must allow the turbine to drive its loads and accelerate to the '
                                 'required speed. Temperature below its ceiling does not prove adequate '
                                 'acceleration. Conversely, visible acceleration does not cancel a temperature '
                                 'exceedance. Note the time the fuel was turned on, the light-up and the '
                                 'successive speeds, then compare them with the manual’s limits. A hot start and '
                                 'a hung start can occur together.\n'
                                 '\n'
                                 'Example: the engine has lit and the temperature stays below its limit, but '
                                 'speed stagnates below idle beyond the time allowed. This is a hung start '
                                 'despite a correct temperature: the manual’s procedure applies. These readings '
                                 'do not say whether the cause is the starter supply, the airflow or the fuel '
                                 'control. The figures in the questions are for training: they are not the '
                                 'limits of your aircraft.',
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
                              'pas nécessaire pour appeler un phénomène décrochage. Certains manuels regroupent '
                              'les deux sous le nom « stall/surge ». Retenez la différence physique : le '
                              'décrochage est local, le pompage touche tout le compresseur. Une extinction '
                              'décrit la perte de combustion ; un bruit isolé ne prouve ni extinction ni rupture '
                              'mécanique.\n'
                              '\n'
                              'Une distorsion d’entrée ou un dommage d’aube peut modifier les incidences et la '
                              'marge de stabilité. Un retour des indications dans leur plage ne démontre pas '
                              'l’absence de dommage. Gardez la maîtrise de l’avion, recoupez les indications, '
                              'confirmez le moteur concerné, puis appliquez la procédure du type : aucun geste '
                              'd’arrêt ou de rallumage ne vaut pour tous les moteurs.\n'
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
                                 'Reversal is therefore not necessary to call a phenomenon stall. Some manuals '
                                 'group both under the name “stall/surge”. Remember the physical difference: a '
                                 'stall is local, a surge affects the whole compressor. Flameout means loss of '
                                 'combustion; one noise proves neither flameout nor mechanical failure.\n'
                                 '\n'
                                 'Inlet distortion or blade damage can alter incidence and stability margin. '
                                 'Indications returning within their bands do not establish absence of damage. '
                                 'Keep control of the aircraft, cross-check the indications, confirm the '
                                 'affected engine, then apply the procedure for the type: no shutdown or relight '
                                 'action is valid for every engine.\n'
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
                                   'turbine prend de l’énergie au gaz et la lui transmet par l’arbre. Si les '
                                   'deux fournissaient du travail, rien ne comprimerait l’air ; si les deux en '
                                   'recevaient, rien n’entraînerait le compresseur. Ce bilan ne donne pas la '
                                   'poussée.',
                    'explanation_en': 'The compressor absorbs work to raise total pressure; the turbine takes '
                                      'energy from the gas and passes it on through the shaft. If both delivered '
                                      'work, nothing would compress the air; if both received work, nothing '
                                      'would drive the compressor. This balance does not give the thrust.',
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
                    'question': 'Dans la turbine, la température totale du gaz baisse fortement ; dans la tuyère '
                                'placée derrière, elle reste presque constante. Pourquoi ?',
                    'question_en': 'In the turbine, the total temperature of the gas falls sharply; in the '
                                   'nozzle behind it, it stays almost constant. Why?',
                    'options': ['La turbine détend le gaz ; la tuyère ne le détend pas',
                                'La turbine accélère le gaz ; la tuyère le ralentit',
                                'La turbine change la chaleur en pression ; la tuyère, la pression en vitesse',
                                'La turbine prend du travail au gaz ; la tuyère ne lui en prend pas'],
                    'options_en': ['The turbine expands the gas; the nozzle does not expand it',
                                   'The turbine speeds the gas up; the nozzle slows it down',
                                   'The turbine turns heat into pressure; the nozzle turns pressure into speed',
                                   'The turbine takes work from the gas; the nozzle takes none'],
                    'correct_answer': 'La turbine prend du travail au gaz ; la tuyère ne lui en prend pas',
                    'explanation': 'La température totale mesure toute l’énergie du gaz, vitesse comprise. La '
                                   'turbine en prend une partie, qu’elle envoie sur l’arbre : elle baisse. La '
                                   'tuyère n’entraîne aucun arbre : elle change de la chaleur en vitesse, donc '
                                   'seule la température statique y baisse. Turbine et tuyère détendent toutes '
                                   'les deux le gaz : la détente n’explique pas la différence. Et la pression '
                                   'baisse aussi dans la turbine, elle n’y est pas créée.',
                    'explanation_en': 'Total temperature measures all the energy of the gas, speed included. The '
                                      'turbine takes part of it and sends it to the shaft: it falls. The nozzle '
                                      'drives no shaft: it turns heat into speed, so only static temperature '
                                      'falls there. Turbine and nozzle both expand the gas: expansion does not '
                                      'explain the difference. And pressure also falls in the turbine, it is not '
                                      'created there.',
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
                    'question': 'Le rotor d’un réacteur reçoit 7,8 MW de sa turbine. Le compresseur absorbe 6,4 '
                                'MW, les accessoires 0,3 MW et les pertes 0,2 MW. Quel est le bilan, et que fait '
                                'le régime ?',
                    'question_en': 'A jet engine rotor receives 7.8 MW from its turbine. The compressor absorbs '
                                   '6.4 MW, the accessories 0.3 MW and losses 0.2 MW. What is the balance, and '
                                   'what does the rotational speed do?',
                    'options': ['−0,9 MW ; décélération',
                                '0 MW ; régime déjà stabilisé',
                                '+0,9 MW ; accélération',
                                '+1,4 MW ; accélération'],
                    'options_en': ['−0.9 MW; deceleration',
                                   '0 MW; already steady speed',
                                   '+0.9 MW; acceleration',
                                   '+1.4 MW; acceleration'],
                    'correct_answer': '+0,9 MW ; accélération',
                    'explanation': '7,8 − 6,4 − 0,3 − 0,2 = +0,9 MW. Cet excédent accélère le rotor : le régime '
                                   'augmente jusqu’à ce que le bilan revienne à zéro. Trouver 1,4 MW, c’est '
                                   'oublier les accessoires et les pertes ; −0,9 inverse le signe ; un bilan nul '
                                   'n’existe qu’à régime stable, ce qui n’est pas le cas ici. Ces chiffres ne '
                                   'donnent pas la rapidité de l’accélération.',
                    'explanation_en': '7.8 − 6.4 − 0.3 − 0.2 = +0.9 MW. This surplus accelerates the rotor: '
                                      'speed increases until the balance returns to zero. Finding 1.4 MW means '
                                      'forgetting the accessories and losses; −0.9 reverses the sign; a zero '
                                      'balance exists only at steady speed, which is not the case here. These '
                                      'figures do not tell how fast it accelerates.',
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
                    'question': 'Dans une chambre de combustion, la pression totale passe de 1 500 kPa à '
                                'l’entrée à 1 440 kPa à la sortie, et la température totale de 650 K à 1 380 K. '
                                'Comment interpréter ces mesures ?',
                    'question_en': 'In a combustion chamber, total pressure goes from 1,500 kPa at the inlet to '
                                   '1,440 kPa at the outlet, and total temperature from 650 K to 1,380 K. How '
                                   'should these measurements be interpreted?',
                    'options': ['Apport de chaleur anormal : la pression totale devrait monter',
                                'Apport de chaleur avec perte de pression totale de 4 %',
                                'Apport de chaleur à pression constante : 4 % d’erreur de mesure',
                                'Détente dans la turbine, avec du travail fourni à l’arbre'],
                    'options_en': ['Abnormal heat addition: total pressure should rise',
                                   'Heat addition with a 4% total-pressure loss',
                                   'Heat addition at constant pressure: 4% measurement error',
                                   'Expansion in the turbine, with work delivered to the shaft'],
                    'correct_answer': 'Apport de chaleur avec perte de pression totale de 4 %',
                    'explanation': 'Perte de pression totale : (1 500 − 1 440)/1 500 = 4 %. La température monte '
                                   ': le carburant brûle et apporte de la chaleur. Le cycle idéal de Brayton '
                                   'suppose une pression constante, mais une chambre réelle en perd toujours un '
                                   'peu : l’écart n’est pas une erreur de mesure. La combustion ne fait pas '
                                   'monter la pression, contrairement à un moteur à pistons. Une détente dans la '
                                   'turbine ferait baisser la température au lieu de l’élever.',
                    'explanation_en': 'Total-pressure loss: (1,500 − 1,440)/1,500 = 4%. The temperature rises: '
                                      'fuel is burning and adding heat. The ideal Brayton cycle assumes constant '
                                      'pressure, but a real chamber always loses a little: the difference is not '
                                      'a measurement error. Combustion does not raise the pressure, unlike in a '
                                      'piston engine. Expansion in the turbine would lower the temperature '
                                      'instead of raising it.',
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
                    'question': 'Un turbofan aspire 690 kg/s d’air, dont 115 kg/s passent dans le cœur. Quels '
                                'sont le taux de dilution et la part de l’air qui contourne le cœur ?',
                    'question_en': 'A turbofan takes in 690 kg/s of air, of which 115 kg/s goes through the '
                                   'core. What are the bypass ratio and the share of the air that bypasses the '
                                   'core?',
                    'options': ['5 / 83,3 %', '6 / 85,7 %', '0,2 / 16,7 %', '5 / 16,7 %'],
                    'options_en': ['5 / 83.3%', '6 / 85.7%', '0.2 / 16.7%', '5 / 16.7%'],
                    'correct_answer': '5 / 83,3 %',
                    'explanation': 'Débit secondaire : 690 − 115 = 575 kg/s. Taux de dilution : 575/115 = 5. '
                                   'Part secondaire : 575/690 = 83,3 %. Trouver 6, c’est diviser le débit total '
                                   'par celui du cœur, au lieu du débit secondaire ; 0,2 inverse le rapport ; '
                                   '16,7 % est la part du cœur. Ce partage de l’air ne donne pas celui de la '
                                   'poussée.',
                    'explanation_en': 'Bypass flow: 690 − 115 = 575 kg/s. Bypass ratio: 575/115 = 5. Bypass '
                                      'share: 575/690 = 83.3%. Finding 6 means dividing the total flow, instead '
                                      'of the bypass flow, by the core flow; 0.2 inverts the ratio; 16.7% is the '
                                      'share of the core. This split of the air does not give that of the thrust.',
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
                    'question': 'Certains turbopropulseurs à turbine libre peuvent tourner au parking avec '
                                'l’hélice bloquée par un frein. Qu’est-ce qui le permet ?',
                    'question_en': 'Some free-turbine turboprops can run on the stand with the propeller held by '
                                   'a brake. What makes this possible?',
                    'options': ['Un embrayage sépare l’hélice du compresseur pendant le freinage',
                                'Le réducteur absorbe l’écart de régime entre l’hélice et le compresseur',
                                'Le démarreur entraîne le compresseur tant que l’hélice est freinée',
                                'L’hélice et le compresseur ont chacun leur turbine, sans arbre commun'],
                    'options_en': ['A clutch separates the propeller from the compressor during braking',
                                   'The gearbox absorbs the speed difference between propeller and compressor',
                                   'The starter drives the compressor as long as the propeller is braked',
                                   'The propeller and the compressor each have a turbine, with no common shaft'],
                    'correct_answer': 'L’hélice et le compresseur ont chacun leur turbine, sans arbre commun',
                    'explanation': 'Une première turbine entraîne le compresseur : c’est le générateur de gaz. '
                                   'Ses gaz passent ensuite dans la turbine libre, qui entraîne l’hélice par le '
                                   'réducteur. Aucun arbre ne relie les deux : l’hélice peut être arrêtée, ou '
                                   'tourner à un autre régime que le compresseur, sans embrayage. Le réducteur '
                                   'garde un rapport fixe et n’absorbe aucun écart ; le démarreur ne sert plus '
                                   'une fois le moteur lancé.',
                    'explanation_en': 'A first turbine drives the compressor: this is the gas generator. Its gas '
                                      'then goes through the free turbine, which drives the propeller through '
                                      'the gearbox. No shaft links the two: the propeller can be stopped, or '
                                      'turn at a different speed from the compressor, without a clutch. The '
                                      'gearbox has a fixed ratio and absorbs no difference; the starter is no '
                                      'longer used once the engine is running.',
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
                    'question': 'Sur un réacteur à double corps, N1 affiche 90 % (100 % = 10 000 tr/min) et N2 '
                                'affiche 85 % (100 % = 16 000 tr/min). Quel corps tourne le plus vite ?',
                    'question_en': 'On a two-spool jet engine, N1 reads 90% (100% = 10,000 rpm) and N2 reads 85% '
                                   '(100% = 16,000 rpm). Which spool turns faster?',
                    'options': ['N1 = 9 000 ; N2 = 8 500 tr/min, donc N1 plus rapide',
                                'N1 = 11 111 ; N2 = 18 824 tr/min, donc N2 plus rapide',
                                'N1 = 9 000 ; N2 = 13 600 tr/min, donc N2 plus rapide',
                                'N1 = 14 400 ; N2 = 8 500 tr/min, donc N1 plus rapide'],
                    'options_en': ['N1 = 9,000; N2 = 8,500 rpm, so N1 is faster',
                                   'N1 = 11,111; N2 = 18,824 rpm, so N2 is faster',
                                   'N1 = 9,000; N2 = 13,600 rpm, so N2 is faster',
                                   'N1 = 14,400; N2 = 8,500 rpm, so N1 is faster'],
                    'correct_answer': 'N1 = 9 000 ; N2 = 13 600 tr/min, donc N2 plus rapide',
                    'explanation': 'N1 : 0,90 × 10 000 = 9 000 tr/min ; N2 : 0,85 × 16 000 = 13 600 tr/min. Le '
                                   'corps N2 tourne donc plus vite, avec un pourcentage pourtant plus faible. '
                                   'Trouver 14 400 et 8 500, c’est échanger les deux références ; 9 000 et 8 '
                                   '500, c’est prendre 10 000 tr/min pour les deux ; 11 111 et 18 824, c’est '
                                   'diviser par le pourcentage au lieu de multiplier.',
                    'explanation_en': 'N1: 0.90 × 10,000 = 9,000 rpm; N2: 0.85 × 16,000 = 13,600 rpm. The N2 '
                                      'spool therefore turns faster, although its percentage is lower. Finding '
                                      '14,400 and 8,500 means swapping the two references; 9,000 and 8,500 means '
                                      'using 10,000 rpm for both; 11,111 and 18,824 means dividing by the '
                                      'percentage instead of multiplying.',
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
                    'question': 'Au démarrage, la température ne doit pas dépasser 790 °C. Après l’allumage, '
                                'elle atteint 812 °C alors que le régime augmente normalement. Que faut-il faire '
                                '?',
                    'question_en': 'During engine start, the temperature must not exceed 790 °C. After light-up, '
                                   'it reaches 812 °C while engine speed increases normally. What should be done?',
                    'options': ['Poursuivre : la température baissera quand le régime augmentera',
                                'Interrompre le démarrage : c’est un hot start',
                                'Interrompre le démarrage : c’est un hung start',
                                'Poursuivre : cette limite vaut pour le ralenti stabilisé'],
                    'options_en': ['Continue: the temperature will fall as speed increases',
                                   'Abort the start: this is a hot start',
                                   'Abort the start: this is a hung start',
                                   'Continue: this limit applies to stabilised idle'],
                    'correct_answer': 'Interrompre le démarrage : c’est un hot start',
                    'explanation': '812 °C dépasse la limite de 790 °C : c’est un hot start, et le démarrage '
                                   's’interrompt selon la procédure du manuel. Un régime qui augmente ne '
                                   'compense pas ce dépassement, qui peut abîmer la turbine en quelques '
                                   'secondes. Un hung start est autre chose : le régime plafonne sous le '
                                   'ralenti. La limite de démarrage s’applique dès l’allumage, sans attendre le '
                                   'ralenti.',
                    'explanation_en': '812 °C exceeds the 790 °C limit: this is a hot start, and the start is '
                                      'aborted following the manual’s procedure. Increasing speed does not make '
                                      'up for this exceedance, which can damage the turbine within seconds. A '
                                      'hung start is something else: speed stagnates below idle. The starting '
                                      'limit applies from light-up, without waiting for idle.',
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
                    'question': 'D’après le manuel, on interrompt le démarrage si, après l’allumage, N2 reste '
                                'sous 52 % sans augmenter pendant plus de 10 s, ou si la température dépasse 780 '
                                '°C. L’annexe donne les relevés. Que faut-il faire à t = 24 s ?',
                    'question_en': 'According to the manual, the start is aborted if, after light-up, N2 stays '
                                   'below 52% without increasing for more than 10 s, or if the temperature '
                                   'exceeds 780 °C. The annex gives the readings. What should be done at t = 24 '
                                   's?',
                    'options': ['Interrompre : N2 n’augmente plus depuis 16 s',
                                'Interrompre : la température dépasse sa limite',
                                'Poursuivre : N2 n’est constant que depuis 8 s',
                                'Poursuivre : N2 est stabilisé au ralenti'],
                    'options_en': ['Abort: N2 has not increased for 16 s',
                                   'Abort: the temperature exceeds its limit',
                                   'Continue: N2 has been constant for just 8 s',
                                   'Continue: N2 has stabilised at idle'],
                    'correct_answer': 'Interrompre : N2 n’augmente plus depuis 16 s',
                    'explanation': 'L’allumage est constaté à 8 s, avec N2 à 32 %. À 24 s, N2 est toujours à 32 '
                                   '% : 16 s sans augmentation, sous 52 %. Le délai de 10 s est dépassé, il faut '
                                   'interrompre. Compter depuis le relevé de 16 s ne donne que 8 s, à tort. La '
                                   'température, 615 °C, reste sous 780 °C. Un régime constant n’est pas '
                                   'forcément le ralenti : ici il plafonne bien trop bas.',
                    'explanation_en': 'Light-up is observed at 8 s, with N2 at 32%. At 24 s, N2 is still at 32%: '
                                      '16 s without increase, below 52%. The 10 s limit is exceeded, so the '
                                      'start must be aborted. Counting from the 16 s reading gives just 8 s, '
                                      'wrongly. The temperature, 615 °C, stays below 780 °C. A constant speed is '
                                      'not necessarily idle: here it stagnates far too low.',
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
                    'question': 'Après l’allumage, le régime est sous le ralenti et la température est normale. '
                                'Quelle comparaison permet de dire si le démarrage est suspendu (hung start) ?',
                    'question_en': 'After light-up, engine speed is below idle and the temperature is normal. '
                                   'Which comparison tells whether this is a hung start?',
                    'options': ['La température, comparée à la limite de décollage',
                                'Le régime lu, comparé à celui de l’autre moteur',
                                'La pression d’huile, comparée à son minimum au ralenti',
                                'L’évolution du régime, comparée au délai du manuel'],
                    'options_en': ['The temperature, compared with the take-off limit',
                                   'The speed read, compared with that of the other engine',
                                   'The oil pressure, compared with its minimum at idle',
                                   'The speed trend, compared with the manual’s time limit'],
                    'correct_answer': 'L’évolution du régime, comparée au délai du manuel',
                    'explanation': 'Un hung start est une accélération insuffisante : il faut voir si le régime '
                                   'augmente encore, et depuis combien de temps, puis comparer au délai du '
                                   'manuel. Une seule lecture, même comparée à l’autre moteur, ne montre pas la '
                                   'tendance. La limite de température de décollage concerne une autre phase. '
                                   'Une pression d’huile correcte se surveille, mais ne dit rien de '
                                   'l’accélération.',
                    'explanation_en': 'A hung start is insufficient acceleration: you must see whether speed is '
                                      'still increasing, and for how long, then compare with the manual’s time '
                                      'limit. A single reading, even compared with the other engine, does not '
                                      'show the trend. The take-off temperature limit concerns another phase. '
                                      'Correct oil pressure must be monitored, but says nothing about '
                                      'acceleration.',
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
                    'question': 'Au démarrage, le démarreur entraîne le moteur et le carburant est ouvert, mais '
                                'l’allumage ne vient pas dans le délai du manuel. Quel est le danger ?',
                    'question_en': 'During engine start, the starter is turning the engine and the fuel is on, '
                                   'but light-up does not occur within the manual’s time limit. What is the '
                                   'danger?',
                    'options': ['Un pompage du compresseur, si le carburant reste ouvert',
                                'Une survitesse du rotor, si le démarreur reste engagé',
                                'Un feu du carburant accumulé, s’il finit par s’enflammer',
                                'Une extinction du moteur, si le démarreur est coupé'],
                    'options_en': ['A compressor surge, if the fuel stays on',
                                   'A rotor overspeed, if the starter stays engaged',
                                   'A fire of the accumulated fuel, if it eventually ignites',
                                   'An engine flame-out, if the starter is switched off'],
                    'correct_answer': 'Un feu du carburant accumulé, s’il finit par s’enflammer',
                    'explanation': 'Sans allumage, le carburant injecté ne brûle pas et s’accumule dans le '
                                   'moteur : c’est un wet start. S’il s’enflamme plus tard, il peut provoquer un '
                                   'feu dans la tuyère (tailpipe fire) ou une forte surchauffe. On coupe donc le '
                                   'carburant, puis on ventile le moteur comme le prévoit le manuel. Rien ne '
                                   'brûle encore : il n’y a ni flamme à éteindre, ni énergie pour un pompage ou '
                                   'une survitesse. La cause, allumage ou carburant, reste à chercher.',
                    'explanation_en': 'Without light-up, the injected fuel does not burn and accumulates in the '
                                      'engine: this is a wet start. If it ignites later, it can cause a fire in '
                                      'the jet pipe (tailpipe fire) or a severe overheat. So the fuel is shut '
                                      'off, then the engine is ventilated as laid down in the manual. Nothing is '
                                      'burning yet: there is no flame to go out, and no energy for a surge or an '
                                      'overspeed. The cause, ignition or fuel, still has to be found.',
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
                    'question': 'Sur quelques aubes du compresseur, les filets d’air se décollent ; l’air '
                                'continue de traverser le moteur vers l’arrière, sans oscillation d’ensemble. De '
                                'quoi s’agit-il ?',
                    'question_en': 'On a few compressor blades the airflow separates; air still flows rearwards '
                                   'through the engine, with no overall oscillation. What is this?',
                    'options': ['D’un fonctionnement normal du compresseur',
                                'D’un décrochage du compresseur (stall)',
                                'D’un pompage du moteur (surge)',
                                'D’une extinction du moteur (flame-out)'],
                    'options_en': ['Normal compressor operation',
                                   'A compressor stall',
                                   'An engine surge',
                                   'An engine flame-out'],
                    'correct_answer': 'D’un décrochage du compresseur (stall)',
                    'explanation': 'Des filets d’air décollés sur quelques aubes : c’est un décrochage du '
                                   'compresseur, comparable à celui d’une aile. Il reste local. Le pompage '
                                   'touche tout le compresseur : le débit oscille ou s’inverse, souvent avec des '
                                   'détonations. Rien de tel ici, mais le fonctionnement n’est pas normal pour '
                                   'autant : le décrochage peut s’étendre et finir en pompage. Une extinction '
                                   'est l’arrêt de la combustion.',
                    'explanation_en': 'Separated airflow on a few blades is a compressor stall, comparable to '
                                      'that of a wing. It stays local. A surge affects the whole compressor: the '
                                      'flow oscillates or reverses, often with loud bangs. Nothing of the kind '
                                      'here, but operation is not normal either: the stall may spread and end in '
                                      'a surge. A flame-out is the loss of combustion.',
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
                    'question': 'Des enregistrements montrent de fortes oscillations de pression dans tout le '
                                'compresseur et des inversions passagères du débit ; la combustion reprend après '
                                'chaque à-coup. Quel est ce phénomène ?',
                    'question_en': 'Recordings show large pressure oscillations throughout the compressor and '
                                   'brief flow reversals; combustion resumes after each event. What is this '
                                   'phenomenon?',
                    'options': ['Un pompage (surge)',
                                'Une extinction (flame-out)',
                                'Un décrochage local (stall)',
                                'Une survitesse (overspeed)'],
                    'options_en': ['A surge',
                                   'A flame-out',
                                   'A local stall',
                                   'An overspeed'],
                    'correct_answer': 'Un pompage (surge)',
                    'explanation': 'La pression oscille dans tout le compresseur et le débit s’inverse par '
                                   'moments : c’est le pompage. Un décrochage local ne touche que quelques aubes '
                                   'et n’inverse pas le débit du moteur. Une extinction peut accompagner un '
                                   'pompage, mais ici la combustion reprend à chaque fois. Une survitesse se '
                                   'lirait sur N1 ou N2, au-delà de leur limite.',
                    'explanation_en': 'Pressure oscillates throughout the compressor and the flow reverses at '
                                      'times: this is a surge. A local stall affects a few blades and does not '
                                      'reverse the engine flow. A flame-out may accompany a surge, but here '
                                      'combustion resumes each time. An overspeed would show on N1 or N2, beyond '
                                      'their limit.',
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
                    'question': 'En montée, un moteur a sans doute avalé un oiseau ; ses paramètres sont ensuite '
                                'revenus dans leur plage normale. Que faut-il en penser avant l’inspection ?',
                    'question_en': 'In the climb, an engine has probably ingested a bird; its parameters then '
                                   'returned to their normal range. What should you assume before the inspection?',
                    'options': ['Les aubes sont intactes et la marge au pompage est inchangée',
                                'Les aubes sont intactes, mais la marge au pompage peut être réduite',
                                'Des aubes peuvent être abîmées, mais la marge au pompage est inchangée',
                                'Des aubes peuvent être abîmées et la marge au pompage réduite'],
                    'options_en': ['The blades are intact and the surge margin is unchanged',
                                   'The blades are intact, but the surge margin may be reduced',
                                   'Blades may be damaged, but the surge margin is unchanged',
                                   'Blades may be damaged and the surge margin reduced'],
                    'correct_answer': 'Des aubes peuvent être abîmées et la marge au pompage réduite',
                    'explanation': 'Des paramètres normaux montrent que le moteur fonctionne, pas que ses aubes '
                                   'sont intactes : l’inspection le dira. Une aube déformée reçoit l’air sous un '
                                   'autre angle et peut décrocher plus tôt : la marge au pompage diminue, '
                                   'surtout à forte poussée. Croire les aubes intactes, ou la marge inchangée, '
                                   'c’est prendre l’affichage pour une inspection.',
                    'explanation_en': 'Normal parameters show that the engine is running, not that its blades '
                                      'are intact: the inspection will tell. A bent blade meets the air at a '
                                      'different angle and may stall earlier: the surge margin is reduced, '
                                      'especially at high thrust. Believing that the blades are intact, or the '
                                      'margin unchanged, means taking the display for an inspection.',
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
                    'question': 'En croisière, le moteur gauche déclenche une alerte de température et son '
                                'régime oscille ; le moteur droit est stable. Les deux ont un FADEC. Que faut-il '
                                'faire ?',
                    'question_en': 'In the cruise, the left engine triggers a temperature alert and its speed '
                                   'oscillates; the right engine is steady. Both have a FADEC. What should be '
                                   'done?',
                    'options': ['Surveiller sans agir : le FADEC ramènera le moteur dans ses limites',
                                'Réduire les deux moteurs ensemble pour garder une poussée symétrique',
                                'Tenir la trajectoire, confirmer le moteur en cause, dérouler sa check-list',
                                'Couper aussitôt le moteur gauche, puis chercher la check-list'],
                    'options_en': ['Monitor without acting: the FADEC will bring the engine back within limits',
                                   'Reduce both engines together to keep thrust symmetrical',
                                   'Hold the flight path, confirm the affected engine, run its checklist',
                                   'Shut down the left engine at once, then look for the checklist'],
                    'correct_answer': 'Tenir la trajectoire, confirmer le moteur en cause, dérouler sa check-list',
                    'explanation': 'On tient d’abord la trajectoire, on confirme le moteur touché, puis on '
                                   'déroule la procédure : cet ordre évite de couper le moteur sain. Le FADEC '
                                   'régule et protège, mais il ne répare pas une panne et ne dispense pas '
                                   'd’agir. Réduire aussi le moteur droit prive l’avion de poussée sans rien '
                                   'régler. Couper sans confirmation ni check-list peut transformer la panne '
                                   'd’un moteur en perte des deux.',
                    'explanation_en': 'First hold the flight path, confirm the affected engine, then run the '
                                      'procedure: this order avoids shutting down the healthy engine. The FADEC '
                                      'regulates and protects, but it does not repair a fault and does not '
                                      'relieve you of acting. Reducing the right engine as well takes thrust '
                                      'away without solving anything. Shutting down without confirmation or '
                                      'checklist can turn the failure of one engine into the loss of both.',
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
