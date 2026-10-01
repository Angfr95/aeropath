-- ATPL content only. Preserves accounts, progress and answer history.
BEGIN;
SET LOCAL standard_conforming_strings = on;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Turbines : cycle et surveillance', 'Turbines: cycle and monitoring', '**Objectif :** L’élève peut suivre les transferts d’énergie dans une turbine, vérifier un bilan de puissance et interpréter une séquence anormale sans confondre indice, mécanisme et cause certaine.

## Suivre le flux gazeux

![ATPL_021_001](/illustrations/atpl-021-001.svg)

Dans le cœur d’une turbine, l’air passe par compression, combustion, détente dans la turbine puis échappement. Le compresseur élève la pression et demande de la puissance mécanique ; la turbine extrait de l’énergie des gaz pour entraîner le compresseur et, selon le moteur, une soufflante ou une hélice. Le modèle idéal de Brayton comporte un apport de chaleur à pression constante ; un moteur réel présente des pertes, notamment dans la chambre de combustion.

### Relier pression, chaleur et travail
Le flux de gaz et le transfert mécanique suivent deux chemins : les gaz traversent les organes ; l’arbre transmet du travail de la turbine au compresseur. Dans un modèle adiabatique, le compresseur reçoit du travail et augmente la température totale Tt ; la turbine fournit du travail et diminue Tt. La combustion ajoute de l’énergie thermique ; elle n’entraîne pas directement un arbre. La tuyère transforme une partie de l’énergie du gaz en vitesse, sans fournir le travail mécanique du compresseur. Pt et Tt désignent ici les grandeurs totales ; une baisse de pression statique liée à une accélération ne doit pas être confondue avec une perte de pression totale.

**Exemple guidé fictif :** un compresseur adiabatique reçoit un débit de 12 kg/s à Tt = 320 K et le délivre à 530 K. Avec cp constant fourni de 1 kJ/(kg·K), travail spécifique reçu = cp × (530 − 320) = 210 kJ/kg ; puissance reçue = 12 × 210 = 2 520 kW. Contrôle d’unité : kg/s × kJ/kg = kJ/s = kW. Cette énergie vient de l’arbre, pas d’une combustion dans le compresseur. Dans un modèle de turbine adiabatique, cp × (Tt entrée − Tt sortie) représente au contraire le travail spécifique extrait. Les cp, débits de gaz, prélèvements et pertes réels doivent être pris en compte si le dossier les impose.

**Bilan d’arbre :** puissance turbine − puissance compresseur − accessoires − pertes = variation d’énergie de rotation par seconde. Un solde positif accélère le rotor si aucune autre charge n’est présente ; à régime stabilisé, le solde est nul. Exemple séparé : 9 MW fournis, 7 MW absorbés par le compresseur et 0,5 MW par les accessoires laissent 1,5 MW avant les autres charges. Ce solde n’est pas directement une poussée. Une température ou une pression isolée ne permet pas de calculer le rendement global.

## Identifier les architectures

Un turboréacteur utilise principalement le jet pour la poussée. Un turbofan fait passer une partie du débit autour du cœur ; le taux de dilution est débit secondaire / débit du cœur. Exemple : 800 kg/s autour du cœur pour 100 kg/s dans le cœur donnent 8. Un turbopropulseur fournit l’essentiel de sa propulsion par l’hélice. Les arbres basse et haute pression peuvent tourner à des vitesses différentes ; N1 et N2 désignent des ensembles propres à l’architecture du moteur.

### Ne pas confondre débit, puissance et régime
Débit total = débit du cœur + débit secondaire ; la fraction secondaire est débit secondaire / débit total, distincte du taux de dilution. Un grand débit secondaire ne donne pas à lui seul sa fraction de poussée : les variations de vitesse et les termes de pression comptent aussi. Sur un turbopropulseur à turbine libre, le générateur de gaz alimente une turbine de puissance mécaniquement indépendante de son arbre ; celle-ci entraîne l’hélice par la transmission. Un couplage gazeux n’impose pas l’égalité des régimes.

Un affichage en pourcentage doit être rapporté à sa propre référence : N = pourcentage × régime de référence / 100. Deux valeurs N1/N2 égales en pourcentage ne prouvent pas une égalité en tours par minute. La référence et l’organe associé dépendent du moteur.

## Reconnaître un démarrage anormal

Surveiller la séquence et les limites du manuel : rotation, allumage, température, accélération et pression d’huile. Un hot start correspond à une température de démarrage excessive ; un hung start à une accélération insuffisante, le régime restant sous le ralenti autonome attendu. Une absence d’allumage après admission de carburant peut accumuler du carburant non brûlé. Les seuils, délais et actions d’interruption sont propres au moteur ; ce chapitre n’en invente pas.

### Lire une séquence plutôt qu’un instant
Le démarreur amorce la rotation et donc le débit d’air nécessaire. Après allumage, l’énergie ajoutée doit permettre à la turbine d’entraîner les charges et d’accélérer jusqu’au régime attendu. Une température sous son plafond ne prouve pas que l’accélération est suffisante. Inversement, une accélération visible n’annule pas un dépassement de température. Noter l’origine des temps, l’allumage constaté, les régimes successifs et les critères du dossier. Un hot start et un hung start peuvent coexister : ne pas les traiter comme des causes mutuellement exclusives.

Exemple qualitatif : allumage constaté, température sous plafond, régime sous la plage de ralenti et inchangé pendant le délai maximal fourni. Le critère d’accélération échoue malgré une température admissible ; on suit l’action prévue pour cette séquence. Le dossier ne permet pas de choisir entre alimentation du démarreur, débit d’air, commande carburant ou autre cause. Les limites chiffrées des QCM sont celles de simulateurs fictifs, jamais celles d’un avion réel.

## Distinguer les anomalies en fonctionnement

Un décrochage compresseur est une perturbation aérodynamique de l’écoulement sur les aubages ; un pompage peut concerner l’ensemble du système de compression, avec oscillations et parfois inversion de débit. Bruits, variations de régime ou de température et perte de poussée sont des indices possibles, pas un diagnostic exclusif. Une extinction de flamme est distincte. Les corps étrangers peuvent endommager les aubes. Un FADEC peut assurer des protections, mais ne supprime pas les limitations ni la surveillance du pilote.

### Différencier mécanisme et indice
Le décrochage correspond au décollement de l’écoulement sur des aubages : la compression peut se dégrader localement ou dans une zone tournante. Le pompage est une instabilité globale du système, avec fortes fluctuations de pression et réduction importante ou inversion transitoire du débit. Une inversion n’est donc pas nécessaire pour appeler un phénomène décrochage. Certains documents opérationnels regroupent stall/surge : ici, la distinction physique s’appuie sur les observations spécifiées. Une extinction décrit la perte de combustion ; un bruit isolé ne prouve ni extinction ni rupture mécanique.

Une distorsion d’entrée ou un dommage d’aube peut modifier les incidences et la marge de stabilité. Un retour des indications dans leur plage ne démontre pas l’absence de dommage. Mettre en cohérence les indices disponibles, identifier le moteur concerné et appliquer les procédures propres au type en conservant la maîtrise de l’avion ; aucun geste universel de redémarrage ou d’arrêt n’est déduit de ce chapitre.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 021 comporte 80 questions en 120 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA PHAK — turbines et systèmes](https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems)
- [NASA Glenn — thermodynamique du compresseur](https://www.grc.nasa.gov/www/k-12/airplane/compth.html)
- [NASA Glenn — cycle de Brayton](https://www.grc.nasa.gov/www/k-12/airplane/brayton.html)
- [FAA AC 33.65-1 — définitions physiques stall/surge](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC33.65-1.pdf)
- [FAA — reconnaissance des anomalies de turbofan](https://www.faa.gov/sites/faa.gov/files/aircraft/air_cert/design_approvals/engine_prop/engine_malf_report.pdf)

**Support de révision ATPL(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can trace energy transfers through a turbine engine, check a power balance and interpret an abnormal sequence without confusing evidence, mechanism and proven cause.

## Follow the gas path

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)

In a turbine core, air undergoes compression, combustion, expansion through the turbine and exhaust. The compressor raises pressure and requires shaft power; the turbine extracts gas energy to drive the compressor and, depending on engine type, a fan or propeller. The ideal Brayton model adds heat at constant pressure; real engines have losses, including in the combustor.

### Connect pressure, heat and work
Gas flow and mechanical power follow different paths: gas passes through components; the shaft transfers work from turbine to compressor. In an adiabatic model, the compressor receives work and raises total temperature Tt; the turbine delivers work and lowers Tt. Combustion adds thermal energy; it does not directly drive a shaft. The nozzle converts part of the gas energy into velocity without supplying compressor shaft work. Pt and Tt denote total quantities here; falling static pressure during acceleration must not be confused with total-pressure loss.

**Fictional guided example:** an adiabatic compressor receives 12 kg/s at Tt = 320 K and delivers it at 530 K. With supplied constant cp = 1 kJ/(kg·K), specific work input = cp × (530 − 320) = 210 kJ/kg; power input = 12 × 210 = 2,520 kW. Unit check: kg/s × kJ/kg = kJ/s = kW. This energy comes from the shaft, not combustion inside the compressor. For an adiabatic turbine model, cp × (inlet Tt − outlet Tt) instead represents specific work extracted. Actual cp, gas flows, bleeds and losses must be included when specified.

**Shaft balance:** turbine power − compressor power − accessories − losses = rate of change of rotational energy. A positive balance accelerates the rotor if no other load is present; at steady speed the balance is zero. Separate example: 9 MW supplied, 7 MW absorbed by the compressor and 0.5 MW by accessories leave 1.5 MW before other loads. This balance is not directly thrust. One temperature or pressure cannot establish overall efficiency.

## Identify architectures

A turbojet mainly uses its jet for thrust. A turbofan passes part of the airflow around the core; bypass ratio is bypass flow / core flow. Example: 800 kg/s around the core and 100 kg/s through it give 8. A turboprop obtains most propulsion from its propeller. Low- and high-pressure spools may rotate at different speeds; N1 and N2 refer to assemblies specific to engine architecture.

### Separate flow, power and rotational speed
Total flow = core flow + bypass flow; bypass fraction is bypass flow / total flow, distinct from bypass ratio. A large bypass flow does not alone establish its share of thrust: velocity changes and pressure terms also matter. In a free-turbine turboprop, the gas generator supplies a power turbine mechanically independent of its shaft; the power turbine drives the propeller through the transmission. Gas coupling does not impose equal rotational speeds.

A percentage display uses its own reference: N = percentage × reference speed / 100. Equal N1/N2 percentages do not prove equal revolutions per minute. The reference and associated assembly depend on the engine.

## Recognise an abnormal start

Monitor the manual’s sequence and limits: rotation, ignition, temperature, acceleration and oil pressure. A hot start involves excessive starting temperature; a hung start involves insufficient acceleration, with speed remaining below expected self-sustaining idle. Failure to light after fuel admission may accumulate unburned fuel. Limits, timings and abort actions are engine-specific; this chapter does not invent them.

### Read a sequence rather than a snapshot
The starter establishes rotation and the airflow needed. After light-up, added energy must allow the turbine to drive its loads and accelerate to the required speed. Temperature below its ceiling does not prove adequate acceleration. Conversely, visible acceleration does not cancel a temperature exceedance. Record the time origin, observed light-up, successive speeds and dossier criteria. Hot and hung starts can coexist: they are not mutually exclusive causes.

Qualitative example: light-up confirmed, temperature below ceiling, speed below the idle range and unchanged for the supplied maximum interval. The acceleration criterion fails despite acceptable temperature; follow the specified action for that sequence. The dossier cannot distinguish starter supply, airflow, fuel control or another cause. Numerical MCQ limits belong to fictional simulators, never a real aircraft.

## Distinguish running abnormalities

Compressor stall is aerodynamic flow breakdown over compressor blades; surge may involve the entire compression system, with oscillations and sometimes flow reversal. Noise, speed or temperature fluctuations and thrust loss are possible indications, not an exclusive diagnosis. Flameout is different. Foreign objects can damage blades. FADEC may provide protections but does not remove limitations or pilot monitoring.

### Separate mechanism from evidence
Stall is flow separation over compressor airfoils: compression can deteriorate locally or in a rotating region. Surge is a whole-system instability with large pressure fluctuations and major flow reduction or transient reversal. Reversal is therefore not necessary to call a phenomenon stall. Some operational documents group stall/surge; this chapter’s physical distinction relies on the specified observations. Flameout means loss of combustion; one noise proves neither flameout nor mechanical failure.

Inlet distortion or blade damage can alter incidence and stability margin. Indications returning within their bands do not establish absence of damage. Cross-check available evidence, identify the affected engine and follow type-specific procedures while controlling the aircraft; this chapter supplies no universal restart or shutdown action.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 021 has 80 questions in 120 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-7-aircraft-systems)
- [Reference 4](https://www.grc.nasa.gov/www/k-12/airplane/compth.html)
- [Reference 5](https://www.grc.nasa.gov/www/k-12/airplane/brayton.html)
- [Reference 6](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC33.65-1.pdf)
- [Reference 7](https://www.faa.gov/sites/faa.gov/files/aircraft/air_cert/design_approvals/engine_prop/engine_malf_report.pdf)

**ATPL(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 35, '["ATPL", "mcq-four-options"]', '["L’élève peut suivre les transferts d’énergie dans une turbine, vérifier un bilan de puissance et interpréter une séquence anormale sans confondre indice, mécanisme et cause certaine."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3e9a59-0000-4000-8000-00007c3e9a59', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Suivre le flux gazeux', 3, 3, 'Dans un cœur moteur stabilisé, quel bilan décrit correctement le rôle du compresseur et de la turbine ?', 'In a steady engine core, which balance correctly describes compressor and turbine roles?', '["Le compresseur reçoit du travail ; la turbine en fournit", "Le compresseur fournit du travail ; la turbine en reçoit", "Les deux fournissent du travail par détente des gaz", "Les deux reçoivent du travail pour chauffer les gaz"]', '["The compressor receives work; the turbine delivers work", "The compressor delivers work; the turbine receives work", "Both deliver work through gas expansion", "Both receive work to heat the gas"]', 'Le compresseur reçoit du travail ; la turbine en fournit', 'Le compresseur absorbe du travail pour élever la pression totale ; la turbine extrait de l’énergie du gaz. Inverser les rôles inverse le bilan d’arbre. Attribuer une détente aux deux supprime la compression ; attribuer un travail reçu aux deux laisse sans source mécanique le compresseur. Ce bilan ne chiffre pas la poussée.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'The compressor absorbs work to raise total pressure; the turbine extracts gas energy. Reversing roles reverses the shaft balance. Expansion in both removes compression; work input to both leaves the compressor without a shaft-power source. This balance does not quantify thrust.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3e9a5a-0000-4000-8000-00007c3e9a5a', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Suivre le flux gazeux', 3, 3, 'Dans un modèle adiabatique, une turbine voit sa température totale diminuer et fournit une puissance à l’arbre. Quelle explication distingue ce phénomène de celui d’une tuyère ?', 'In an adiabatic model, a turbine lowers total temperature and supplies shaft power. Which explanation distinguishes this from a nozzle?', '["La turbine ajoute de la chaleur ; la tuyère entraîne l’arbre", "La turbine comprime le gaz ; la tuyère extrait du couple", "La turbine conserve toute l’énergie du gaz comme la tuyère", "La turbine extrait du travail ; la tuyère accélère le gaz"]', '["The turbine adds heat; the nozzle drives the shaft", "The turbine compresses gas; the nozzle extracts torque", "The turbine retains all gas energy like the nozzle", "The turbine extracts work; the nozzle accelerates gas"]', 'La turbine extrait du travail ; la tuyère accélère le gaz', 'Le travail extrait diminue l’enthalpie totale du gaz ; une tuyère adiabatique sans travail d’arbre convertit enthalpie statique en énergie cinétique. Chauffage inverse le transfert ; compression décrit l’autre organe ; conservation de toute l’énergie dans le gaz oublie le travail fourni. Une baisse de température statique seule ne suffirait pas à identifier une turbine.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Extracted work lowers gas total enthalpy; an adiabatic nozzle without shaft work converts static enthalpy into kinetic energy. Heating reverses the transfer; compression describes the other component; retaining all energy in the gas omits delivered work. Falling static temperature alone would not identify a turbine.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3e9a5b-0000-4000-8000-00007c3e9a5b', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Suivre le flux gazeux', 3, 3, 'Rotor fictif : turbine 7,8 MW, compresseur 6,4 MW, accessoires 0,3 MW, pertes 0,2 MW. Aucune autre charge ; inertie positive. Quel solde et quelle tendance instantanée ?', 'Fictional rotor: turbine 7.8 MW, compressor 6.4 MW, accessories 0.3 MW, losses 0.2 MW. No other load; positive inertia. Which balance and instantaneous trend?', '["−0,9 MW ; décélération", "0 MW ; régime déjà stabilisé", "+0,9 MW ; accélération", "+1,4 MW ; accélération"]', '["−0.9 MW; deceleration", "0 MW; already steady speed", "+0.9 MW; acceleration", "+1.4 MW; acceleration"]', '+0,9 MW ; accélération', '7,8 − 6,4 − 0,3 − 0,2 = +0,9 MW. Le solde augmente l’énergie de rotation, donc le régime. 1,4 omet accessoires et pertes ; −0,9 inverse le signe ; zéro impose abusivement un régime stabilisé. Sans inertie chiffrée, on ne calcule pas la vitesse d’accélération ni le régime futur.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', '7.8 − 6.4 − 0.3 − 0.2 = +0.9 MW. The balance increases rotational energy and therefore speed. 1.4 omits accessories and losses; −0.9 reverses sign; zero incorrectly assumes steady speed. Without numerical inertia, acceleration rate and future speed cannot be calculated.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3e9a5c-0000-4000-8000-00007c3e9a5c', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Suivre le flux gazeux', 3, 3, 'Chambre réelle : Pt entrée 1 500 kPa, sortie 1 440 kPa ; Tt passe de 650 à 1 380 K. Quelle lecture respecte le modèle de Brayton et ses limites ?', 'Real combustor: inlet Pt 1,500 kPa, outlet 1,440 kPa; Tt rises from 650 to 1,380 K. Which interpretation respects the Brayton model and its limits?', '["Absence de combustion puisque la pression totale diminue", "Apport de chaleur avec perte de pression totale de 4 %", "Compression produisant une hausse de pression de 4 %", "Détente de turbine fournissant un travail sur l’arbre"]', '["No combustion because total pressure decreases", "Heat addition with a 4% total-pressure loss", "Compression producing a 4% pressure rise", "Turbine expansion delivering shaft work"]', 'Apport de chaleur avec perte de pression totale de 4 %', '(1 500 − 1 440)/1 500 = 0,04. La température totale augmente tandis que la pression totale subit une perte : le modèle idéal à pression constante néglige cette perte. Compression inverse le sens mesuré ; détente avec travail n’explique pas ce chauffage ; baisse de Pt ne signifie pas extinction. Le rendement de combustion n’est pas fourni.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', '(1,500 − 1,440)/1,500 = 0.04. Total temperature rises while total pressure suffers a loss: ideal constant-pressure heat addition neglects that loss. Compression reverses the measured sign; work-producing expansion does not explain this heating; falling Pt does not mean flameout. Combustion efficiency is not supplied.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3e9e1e-0000-4000-8000-00007c3e9e1e', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Identifier les architectures', 3, 3, 'Turbofan fictif sans prélèvement : débit total d’air 690 kg/s, cœur 115 kg/s. Quel couple taux de dilution / fraction du débit total passant en secondaire ?', 'Fictional turbofan without bleed: total airflow 690 kg/s, core 115 kg/s. Which pair is bypass ratio / fraction of total airflow passing through the bypass?', '["5 / 83,3 %", "6 / 85,7 %", "0,2 / 16,7 %", "5 / 16,7 %"]', '["5 / 83.3%", "6 / 85.7%", "0.2 / 16.7%", "5 / 16.7%"]', '5 / 83,3 %', 'Secondaire = 690 − 115 = 575 ; dilution = 575/115 = 5 ; fraction secondaire = 575/690 = 83,3 %. 6 prend le total pour débit secondaire puis normalise ce faux ratio ; 0,2 inverse le ratio et 16,7 % est la fraction du cœur ; 5/16,7 % mélange un ratio juste et la mauvaise fraction. Le partage de poussée reste inconnu.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Bypass = 690 − 115 = 575; ratio = 575/115 = 5; bypass fraction = 575/690 = 83.3%. 6 uses total flow as bypass flow then normalises that false ratio; 0.2 inverts the ratio and 16.7% is the core fraction; 5/16.7% combines the correct ratio with the wrong fraction. Thrust split remains unknown.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3e9e1f-0000-4000-8000-00007c3e9e1f', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Identifier les architectures', 3, 3, 'Un générateur de gaz entraîne son compresseur. Ses gaz alimentent ensuite une turbine mécaniquement indépendante qui entraîne une hélice. Quelle conséquence découle de cette architecture ?', 'A gas generator drives its compressor. Its gases then feed a mechanically independent turbine driving a propeller. Which consequence follows?', '["L’hélice est liée rigidement au régime du compresseur", "Le débit contournant le cœur entraîne seul l’hélice", "La tuyère fournit le couple mécanique à l’hélice", "Les deux arbres peuvent avoir des régimes différents"]', '["Propeller speed is rigidly tied to compressor speed", "Flow bypassing the core alone drives the propeller", "The nozzle supplies mechanical torque to the propeller", "The two shafts may rotate at different speeds"]', 'Les deux arbres peuvent avoir des régimes différents', 'C’est le couplage gazeux d’une turbine libre, pas un arbre rigide commun. Le lien rigide contredit l’énoncé ; un débit secondaire décrit une autre architecture ; la tuyère ne transmet pas ici de couple à l’hélice. Les rapports de réduction et les régimes exacts nécessitent le schéma du moteur.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'This is gas coupling to a free turbine, not one rigid common shaft. A rigid link contradicts the stem; bypass flow describes a different architecture; the nozzle does not transmit propeller torque here. Gear ratios and exact speeds require the engine diagram.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3e9e20-0000-4000-8000-00007c3e9e20', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Identifier les architectures', 3, 3, 'Deux corps : N1 = 90 % d’une référence 10 000 tr/min ; N2 = 85 % d’une référence 16 000 tr/min. Quelle comparaison est correcte ?', 'Two spools: N1 = 90% of a 10,000 rpm reference; N2 = 85% of a 16,000 rpm reference. Which comparison is correct?', '["N1 = 9 000 ; N2 = 8 500 tr/min, donc N1 plus rapide", "N1 = 90 ; N2 = 85 tr/min, donc N1 plus rapide", "N1 = 9 000 ; N2 = 13 600 tr/min, donc N2 plus rapide", "N1 = 14 400 ; N2 = 8 500 tr/min, donc N1 plus rapide"]', '["N1 = 9,000; N2 = 8,500 rpm, so N1 is faster", "N1 = 90; N2 = 85 rpm, so N1 is faster", "N1 = 9,000; N2 = 13,600 rpm, so N2 is faster", "N1 = 14,400; N2 = 8,500 rpm, so N1 is faster"]', 'N1 = 9 000 ; N2 = 13 600 tr/min, donc N2 plus rapide', '0,90 × 10 000 = 9 000 ; 0,85 × 16 000 = 13 600. 14 400/8 500 échange les références ; 9 000/8 500 utilise une référence commune à tort ; 90/85 confond pourcentages et tr/min. Un pourcentage supérieur ne signifie pas un régime absolu supérieur. Aucune limite de survitesse n’est donnée.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', '0.90 × 10,000 = 9,000; 0.85 × 16,000 = 13,600. 14,400/8,500 swaps references; 9,000/8,500 wrongly uses a common reference; 90/85 confuses percentages with rpm. A higher percentage need not mean higher absolute speed. No overspeed limit is given.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3ea1e2-0000-4000-8000-00007c3ea1e2', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Reconnaître un démarrage anormal', 3, 3, 'Simulateur fictif : température maximale de démarrage 790 °C, aucun dépassement admis dans le dossier. Après allumage, 812 °C sont atteints pendant que le régime augmente. Quel critère est établi ?', 'Fictional simulator: maximum starting temperature 790 °C, no exceedance allowed in this dossier. After light-up, temperature reaches 812 °C while speed increases. Which criterion is established?', '["Démarrage acceptable grâce à l’augmentation de régime", "Dépassement de température malgré l’accélération", "Hung start établi par la température seule", "Extinction établie par le dépassement du plafond"]', '["Acceptable start because rotational speed rises", "Temperature exceedance despite acceleration", "Hung start established from temperature alone", "Flameout established by exceeding the ceiling"]', 'Dépassement de température malgré l’accélération', '812 dépasse 790 : le critère thermique échoue. Le hung start exige d’analyser l’accélération et son délai ; un dépassement ne démontre pas une extinction ; l’accélération n’annule pas la limite thermique. Suivre l’action associée dans le simulateur, puis les procédures applicables au type en situation réelle. La cause du dépassement reste indéterminée.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', '812 exceeds 790: the thermal criterion fails. Hung start requires acceleration and timing analysis; an exceedance does not establish flameout; acceleration does not cancel the thermal limit. Follow the simulator’s associated action and type-specific procedures in actual operation. The exceedance cause remains undetermined.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3ea1e3-0000-4000-8000-00007c3ea1e3', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Reconnaître un démarrage anormal', 3, 3, 'Lire l’annexe de démarrage. Son critère impose interruption si le régime reste sous 52 % et sans augmentation pendant plus de 10 s après allumage ; température maximale 780 °C. Quel bilan à t = 24 s ?

![Dossier](/illustrations/atpl-021-001-start-log.svg)', 'Read the start annex. Its criterion requires interruption if speed remains below 52% without increasing for more than 10 s after light-up; maximum temperature 780 °C. What is the assessment at t = 24 s?

![Dossier](/illustrations/en/atpl-021-001-start-log.svg)', '["Critère d’accélération dépassé ; température sous plafond", "Critère thermique dépassé ; accélération suffisante", "Deux critères respectés puisque l’allumage a eu lieu", "Ralenti atteint parce que le régime est devenu constant"]', '["Acceleration criterion exceeded; temperature below ceiling", "Thermal criterion exceeded; adequate acceleration", "Both criteria met because light-up occurred", "Idle reached because speed became constant"]', 'Critère d’accélération dépassé ; température sous plafond', 'L’allumage est à 8 s ; N2 reste à 32 % jusqu’à 24 s : 16 s sans augmentation, supérieur à 10 s, et 32 < 52. 615 < 780 : pas de dépassement thermique documenté. La réponse thermique inverse les constats ; l’allumage seul ne termine pas le démarrage ; stabilité ne signifie pas ralenti autonome. Le critère fourni impose l’interruption, sans identifier la pièce en cause.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Light-up occurs at 8 s; N2 stays at 32% until 24 s: 16 s without increase, exceeding 10 s, and 32 < 52. 615 < 780: no documented temperature exceedance. The thermal answer reverses the observations; light-up alone does not complete a start; stable speed does not mean self-sustaining idle. The supplied criterion requires interruption without identifying a failed component.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7c3ea1e4-0000-4000-8000-00007c3ea1e4', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Reconnaître un démarrage anormal', 3, 3, 'Une photographie montre un régime inférieur au ralenti et une température admissible après allumage. Le délai et l’évolution précédente sont absents. Quelle information permet de distinguer accélération en cours et démarrage suspendu ?', 'A snapshot shows speed below idle and acceptable temperature after light-up. Timing and preceding trend are missing. Which information distinguishes continuing acceleration from a hung start?', '["La limite de température de décollage seulement", "Le régime atteint lors du vol précédent seulement", "La pression d’huile actuelle comme seul critère", "L’évolution du régime et les délais applicables au démarrage"]', '["Only the take-off temperature limit", "Only the speed achieved on the previous flight", "Current oil pressure as the sole criterion", "Speed history and applicable start timing criteria"]', 'L’évolution du régime et les délais applicables au démarrage', 'Il faut un changement dans le temps et le critère du type pour qualifier une accélération insuffisante. La limite de décollage concerne une autre phase ; le vol précédent ne décrit pas cette séquence ; la pression d’huile est à surveiller mais ne remplace pas l’évolution du régime. La photographie seule ne permet pas de conclure hung start.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'A time history and type-specific criterion are needed to identify insufficient acceleration. Take-off limits concern another phase; the previous flight does not describe this sequence; oil pressure needs monitoring but cannot replace speed history. The snapshot alone cannot establish a hung start.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0b9599d4-0000-4000-8000-00000b9599d4', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Reconnaître un démarrage anormal', 3, 3, 'Carburant admis, rotation par démarreur présente, mais aucune indication d’allumage avant la limite de temps fournie. Quel mécanisme et quelle limite de conclusion retenir ?', 'Fuel admitted and starter rotation present, but no light-up indication before the supplied time limit. Which mechanism and limit of inference apply?', '["Pompage établi par la rotation ; cause aérodynamique identifiée", "Ralenti autonome établi par le démarreur ; allumage secondaire", "Carburant non brûlé possible ; cause d’absence d’allumage non établie", "Combustion établie par le débit carburant ; simple défaut de régime"]', '["Surge established by rotation; aerodynamic cause identified", "Self-sustaining idle established by starter; ignition secondary", "Unburned fuel possible; cause of absent light-up unproven", "Combustion established by fuel flow; speed defect only"]', 'Carburant non brûlé possible ; cause d’absence d’allumage non établie', 'Un débit carburant ne démontre pas la combustion : du carburant non brûlé peut s’accumuler. Rotation ne prouve ni pompage ni autonomie sans démarreur. Les autres réponses prennent une indication partielle pour preuve d’un autre mécanisme. Respecter la limite et la procédure du dossier ; ni allumeur ni alimentation ne sont identifiés comme cause certaine.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Fuel flow does not establish combustion: unburned fuel may accumulate. Rotation proves neither surge nor independence from the starter. The other answers treat partial evidence as proof of another mechanism. Respect the dossier limit and procedure; neither igniter nor supply is identified as the proven cause.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0b960e34-0000-4000-8000-00000b960e34', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Distinguer les anomalies en fonctionnement', 3, 3, 'Banc d’essai : décollement mesuré sur une zone d’aubages du compresseur, débit moyen restant vers l’aval, sans oscillation globale importante observée. Quelle interprétation est la mieux étayée ?', 'Test rig: measured separation over a compressor blade region, mean flow still downstream, no major whole-system oscillation observed. Which interpretation is best supported?', '["Fonctionnement sain puisque le débit ne s’inverse pas", "Décrochage local ; pompage global non établi", "Pompage global démontré par tout décollement local", "Extinction de flamme démontrée par le débit aval"]', '["Healthy operation because flow does not reverse", "Local stall; global surge not established", "Global surge proven by any local separation", "Flameout proven by downstream flow"]', 'Décrochage local ; pompage global non établi', 'Le décollement sur les aubages établit le mécanisme de décrochage. Le qualifier automatiquement de pompage confond phénomène local et instabilité globale ; le débit aval ne renseigne pas seul sur la flamme ; l’absence d’inversion n’exclut pas un décrochage. Les observations ne garantissent ni absence de dommage ni stabilité future.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Blade-flow separation establishes the stall mechanism. Automatically calling it surge confuses local breakdown with whole-system instability; downstream flow alone says nothing about the flame; lack of reversal does not exclude stall. These observations guarantee neither absence of damage nor future stability.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0b960e35-0000-4000-8000-00000b960e35', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Distinguer les anomalies en fonctionnement', 3, 3, 'Un enregistrement montre de fortes oscillations globales de pression et des inversions transitoires de débit. La combustion reprend entre les événements. Quel phénomène décrit le mieux ces données ?', 'A recording shows large whole-system pressure oscillations and transient flow reversals. Combustion resumes between events. Which phenomenon best describes the data?', '["Pompage ; extinction permanente non démontrée", "Extinction permanente ; pompage exclu", "Décrochage local seul ; oscillations sans signification", "Survitesse mécanique ; inversion due au régime seul"]', '["Surge; permanent flameout not demonstrated", "Permanent flameout; surge excluded", "Local stall alone; oscillations have no significance", "Mechanical overspeed; reversal due to speed alone"]', 'Pompage ; extinction permanente non démontrée', 'Oscillations globales et inversions de débit soutiennent le pompage. La reprise de combustion contredit une extinction permanente ; réduire le constat à un décollement local ignore la dynamique globale ; aucune limite de régime franchie ne démontre une survitesse. Une extinction transitoire peut être associée sans être synonyme du mécanisme de pompage.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Whole-system oscillations and flow reversals support surge. Resumed combustion contradicts permanent flameout; reducing this to local separation ignores system dynamics; no exceeded speed limit establishes overspeed. Transient flameout may accompany surge without being synonymous with it.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0b960e36-0000-4000-8000-00000b960e36', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Distinguer les anomalies en fonctionnement', 3, 3, 'Après ingestion suspectée, les indications moteur reviennent dans leur plage. Quel raisonnement justifie la poursuite de l’évaluation selon les procédures ?', 'After suspected ingestion, engine indications return within their bands. Which reasoning justifies continued assessment under the procedures?', '["Le retour des indications prouve que les aubes sont intactes", "Une température normale mesure directement la géométrie des aubes", "Un régime normal établit que le débit d’entrée est uniforme", "Un dommage d’aube peut subsister et modifier la marge de stabilité"]', '["Recovered indications prove the blades are intact", "Normal temperature directly measures blade geometry", "Normal speed establishes uniform inlet flow", "Blade damage may remain and alter stability margin"]', 'Un dommage d’aube peut subsister et modifier la marge de stabilité', 'Un dommage peut affecter les incidences ou les performances sans dépassement visible permanent. Le retour dans les plages n’est pas une inspection ; température et régime sont des indices de fonctionnement, pas des mesures de géométrie ou d’uniformité. Les données ne quantifient ni dommage ni marge restante : suivre l’évaluation prescrite.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Damage may affect incidence or performance without a persistent visible exceedance. Recovery within bands is not an inspection; temperature and speed indicate operation rather than blade geometry or flow uniformity. The data quantify neither damage nor remaining margin: follow the prescribed assessment.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0b960e37-0000-4000-8000-00000b960e37', '11ce5bda-0000-4000-8000-000011ce5bda', 'ATPL', 'aircraft_general', 'aircraft_general', 'Distinguer les anomalies en fonctionnement', 3, 3, 'Un moteur équipé de FADEC présente une alerte de température et des oscillations de régime. L’autre moteur est stable. Quel principe guide la réponse sans présumer la cause ?', 'A FADEC-equipped engine shows a temperature alert and speed oscillations. The other engine is steady. Which principle guides the response without assuming the cause?', '["Attribuer l’alerte au capteur car le FADEC protège le moteur", "Appliquer au moteur stable les mêmes actions par symétrie", "Maîtriser l’avion, identifier le moteur et appliquer sa procédure", "Valider l’état moteur par le seul maintien du FADEC actif"]', '["Attribute the alert to a sensor because FADEC protects the engine", "Apply identical actions to the steady engine for symmetry", "Control the aircraft, identify the engine and apply its procedure", "Validate engine condition solely because FADEC remains active"]', 'Maîtriser l’avion, identifier le moteur et appliquer sa procédure', 'Les protections disponibles dépendent du système et ne remplacent pas la surveillance. FADEC actif ne prouve pas l’absence d’anomalie ; une erreur capteur est une hypothèse, pas une cause établie ; la symétrie ne justifie pas d’agir sur un moteur non identifié comme affecté. Le dossier ne prescrit ni arrêt ni redémarrage universel.

![ATPL_021_001](/illustrations/atpl-021-001.svg)', 'Available protections depend on the system and do not replace monitoring. Active FADEC does not prove absence of malfunction; sensor error is a hypothesis, not an established cause; symmetry does not justify acting on an engine not identified as affected. This dossier prescribes no universal shutdown or restart.

![ATPL_021_001](/illustrations/en/atpl-021-001.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Pressurisation : pression, altitude cabine et surveillance', 'Pressurisation: pressure, cabin altitude and monitoring', '**Objectif :** L’élève peut reconstruire pression cabine, différentiel et tendances sur plusieurs états, vérifier simultanément les contraintes fournies et expliquer les limites d’une conclusion fondée sur un seul indicateur.

## Trois indications différentes

![ATPL_021_002](/illustrations/atpl-021-002.svg)

L’altitude cabine est l’altitude de l’atmosphère standard correspondant à la pression dans la cabine. Ce n’est ni l’altitude réelle de l’avion ni une mesure de sa hauteur au-dessus du terrain. La pression différentielle est Δp = p cabine − p extérieure, dans la même unité. Le variomètre cabine indique la vitesse de variation de l’altitude cabine. Exemple fictif : 75 kPa à l’intérieur et 30 kPa à l’extérieur donnent 45 kPa de différentiel.

### Comparer chaque état puis chaque variation
Calculer Δp sur une même ligne, avec deux pressions absolues exprimées dans la même unité. Δp positif : pression intérieure supérieure, charge résultante vers l’extérieur ; Δp négatif : pression extérieure supérieure, charge vers l’intérieur. Ne pas confondre un différentiel qui diminue avec un différentiel négatif.

**Exemple guidé distinct :** cabine/extérieure passent de 85/46 kPa à 82/43 kPa. Les deux différentiels valent 39 kPa. Pourtant, la pression cabine a baissé : son altitude augmente. Contrôle par les variations : changement de Δp = changement de pression cabine − changement de pression extérieure = (−3) − (−3) = 0. Une valeur constante de Δp ne prouve donc pas une cabine constante.

Le taux cabine est (altitude finale − altitude initiale)/durée. Exemple : 6 400 à 7 000 ft en 2 min donnent +300 ft/min. Ce signe positif décrit une altitude cabine croissante, donc une pression cabine décroissante, pas nécessairement une montée de l’avion. L’échelle pression/altitude est non linéaire : ne pas convertir un nombre de kPa en pieds par un facteur constant inventé.

## Réguler le débit de sortie

Sur un système classique alimenté en air, le contrôleur agit sur la vanne de décharge (outflow valve) pour régler la pression cabine. À alimentation et conditions extérieures comparables, ouvrir davantage la sortie tend à réduire la pression cabine et à augmenter son altitude ; fermer la sortie produit la tendance inverse. Ce raisonnement suppose un débit entrant disponible et ne remplace pas le schéma propre à l’avion. Ventilation, température et pressurisation sont liées mais ne mesurent pas la même fonction.

### Expliciter le modèle de régulation
Sur un court intervalle, si volume et température cabine sont approximativement constants, la pression suit la masse d’air contenue. Variation de masse par seconde = débit entrant − débit sortant total, fuites comprises. La sortie contrôlée n’est donc qu’un terme du bilan. Fermer la vanne ne produit pas d’air : avec alimentation perdue et fuite restante, la pression peut continuer à baisser. La position commandée ne prouve pas la position réelle. Pour conclure à une vanne défaillante, il faut des indices supplémentaires, notamment alimentation, position réelle et étanchéité.

## Respecter les limites de structure

En montée de l’avion, une pression cabine constante et une pression extérieure décroissante augmentent Δp. Une fois la limite différentielle atteinte, le système ne peut pas conserver indéfiniment la même altitude cabine : celle-ci augmente si l’avion continue sa montée. La soupape de surpression limite un différentiel positif excessif ; une protection de pression négative évite un différentiel extérieur supérieur à l’intérieur au-delà des limites prévues. Les valeurs limites sont propres au type.

### Croiser les contraintes
Si le dossier fournit Δp maximal = L, il faut p cabine ≤ p extérieure + L. Une pression cabine minimale Pmin impose en parallèle p cabine ≥ Pmin. L’intervalle possible est donc [Pmin ; p extérieure + L] : si sa borne supérieure est inférieure à Pmin, aucun réglage cabine ne satisfait les deux à cet état extérieur.

**Exemple fictif :** Pmin = 66 kPa, L = 61 kPa, extérieur = 22 kPa : cabine admissible selon ces deux seuls critères entre 66 et 83 kPa. Refaire ce contrôle pour chaque état ; vérifier séparément le taux de variation et les autres limites. Ce domaine pédagogique n’est pas une enveloppe d’un avion réel. La soupape différentielle protège une contrainte structurale ; son intervention ne garantit pas une altitude cabine acceptable.

## Surveiller et réagir

Une perte de pressurisation peut accroître rapidement l’altitude cabine et provoquer une hypoxie. La réponse suit les procédures de l’avion : utilisation rapide de l’oxygène si requise, maîtrise de la trajectoire et descente d’urgence lorsque nécessaire, en tenant compte du relief et des contraintes pertinentes. Il n’existe pas de seuil universel inventé pour ce chapitre. Une pression cabine proche de la pression extérieure ne prouve pas que l’air est respirable à haute altitude. Avant ouverture des portes, vérifier la dépressurisation selon la procédure.

### Différencier surveillance, cause et autorisation
Une hausse d’altitude cabine et une baisse de Δp en palier sont compatibles avec une perte de pression cabine. Elles ne distinguent pas à elles seules fuite, alimentation insuffisante ou mauvaise régulation. Les actions de protection prévues par le type ne doivent pas attendre cette identification complète. Un indicateur revenu dans sa plage ne résout pas automatiquement une alerte ni n’autorise l’ouverture des portes.

Pour comprendre une pression résiduelle au sol, le modèle d’un panneau plan donne force nette = Δp × surface, avec 1 kPa = 1 000 Pa et 1 Pa = 1 N/m². Exemple indépendant : 0,9 kPa sur 1,1 m² donnent 990 N vers l’extérieur. Cette force théorique ne décrit ni les verrous ni l’effort d’ouverture d’une porte réelle ; l’autorisation d’ouverture suit la procédure du type.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 021 comporte 80 questions en 120 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA PHAK — aircraft systems](https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf)
- [FAA — pressurisation, régulation et limites des indices](https://www.faa.gov/lessons_learned/transport_airplane/accidents/HCY522)

**Support de révision ATPL(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can reconstruct cabin pressure, differential and trends across successive states, check supplied constraints together and explain the limits of a conclusion based on one indication.

## Three different indications

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)

Cabin altitude is the standard-atmosphere altitude corresponding to cabin pressure. It is neither the aircraft’s true altitude nor its height above terrain. Differential pressure is Δp = cabin pressure − outside pressure, using the same unit. Cabin vertical speed indicates the rate of change of cabin altitude. Fictional example: 75 kPa inside and 30 kPa outside give a 45 kPa differential.

### Compare each state, then each change
Calculate Δp within one row, using two absolute pressures in the same unit. Positive Δp means higher internal pressure and outward net loading; negative Δp means higher external pressure and inward loading. Decreasing differential is not the same as negative differential.

**Separate guided example:** cabin/outside pressures change from 85/46 kPa to 82/43 kPa. Both differentials are 39 kPa. Yet cabin pressure has fallen, so cabin altitude rises. Cross-check through changes: change in Δp = cabin-pressure change − outside-pressure change = (−3) − (−3) = 0. Constant Δp therefore does not prove a constant cabin state.

Cabin rate is (final altitude − initial altitude)/duration. Example: 6,400 to 7,000 ft in 2 min gives +300 ft/min. Positive means increasing cabin altitude and decreasing cabin pressure, not necessarily aircraft climb. The pressure/altitude scale is nonlinear: do not invent a constant kPa-to-feet conversion.

## Regulate outflow

In a conventional air-supplied system, the controller operates the outflow valve to regulate cabin pressure. With comparable supply and external conditions, opening the outlet further tends to reduce cabin pressure and increase cabin altitude; closing it produces the opposite tendency. This reasoning assumes available inflow and does not replace the aircraft-specific schematic. Ventilation, temperature and pressurisation are related but are not the same function.

### State the regulation model
Over a short interval with approximately constant cabin volume and temperature, pressure follows the contained air mass. Mass change per second = inflow − total outflow, including leakage. Controlled outflow is only one part of that balance. Closing a valve does not produce air: with lost supply and remaining leakage, pressure may keep falling. Commanded position does not establish actual position. Identifying valve failure needs further evidence, including supply, actual position and leakage.

## Respect structural limits

As the aircraft climbs, constant cabin pressure and decreasing outside pressure increase Δp. Once the differential limit is reached, the system cannot indefinitely maintain the same cabin altitude: cabin altitude increases if the aircraft continues climbing. A positive-pressure relief valve limits excessive positive differential; negative-pressure protection prevents outside pressure exceeding inside pressure beyond the intended limits. Limit values are type-specific.

### Combine constraints
If the dossier gives maximum Δp = L, cabin pressure must be ≤ outside pressure + L. A minimum cabin pressure Pmin simultaneously requires cabin pressure ≥ Pmin. The feasible interval is [Pmin; outside pressure + L]: if its upper bound falls below Pmin, no cabin setting meets both at that outside state.

**Fictional example:** Pmin = 66 kPa, L = 61 kPa, outside = 22 kPa: cabin pressure satisfies these two criteria between 66 and 83 kPa. Repeat for each state; check rate of change and other limits separately. This training domain is not a real-aircraft envelope. Differential relief protects a structural constraint; its operation does not guarantee acceptable cabin altitude.

## Monitor and respond

Loss of pressurisation can rapidly increase cabin altitude and cause hypoxia. Follow aircraft procedures: prompt oxygen use when required, flight-path control and emergency descent when necessary, considering terrain and relevant constraints. This chapter invents no universal threshold. Cabin pressure close to outside pressure does not establish breathable conditions at high altitude. Before opening doors, verify depressurisation according to procedure.

### Separate monitoring, cause and permission
Rising cabin altitude and falling Δp in level flight are consistent with lost cabin pressure. They do not alone distinguish leakage, inadequate supply or incorrect regulation. Type-specific protective actions must not wait for complete cause identification. An indication returning within its band does not automatically resolve an alert or authorise door opening.

To understand residual ground pressure, a flat-panel model gives net force = Δp × area, with 1 kPa = 1,000 Pa and 1 Pa = 1 N/m². Separate example: 0.9 kPa over 1.1 m² gives 990 N outward. This theoretical force describes neither locks nor actual door-opening effort; opening permission follows the aircraft procedure.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 021 has 80 questions in 120 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/sites/faa.gov/files/09_phak_ch7.pdf)
- [Reference 4](https://www.faa.gov/lessons_learned/transport_airplane/accidents/HCY522)

**ATPL(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 2, 1, 35, '["ATPL", "mcq-four-options"]', '["L’élève peut reconstruire pression cabine, différentiel et tendances sur plusieurs états, vérifier simultanément les contraintes fournies et expliquer les limites d’une conclusion fondée sur un seul indicateur."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6abf9-0000-4000-8000-000018c6abf9', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Trois indications différentes', 3, 3, 'Cabine 81 kPa, extérieur 37 kPa. Quel différentiel et quel sens de charge résultante ?', 'Cabin 81 kPa, outside 37 kPa. What differential and direction of net loading?', '["+44 kPa, vers l’extérieur", "−44 kPa, vers l’intérieur", "118 kPa, vers l’extérieur", "2,19 kPa, vers l’extérieur"]', '["+44 kPa, outward", "−44 kPa, inward", "118 kPa, outward", "2.19 kPa, outward"]', '+44 kPa, vers l’extérieur', '81 − 37 = +44 kPa ; la pression interne est supérieure. −44 inverse les termes ; 118 additionne deux pressions absolues ; 2,19 divise les pressions et attribue à tort une unité à un rapport. Aucun seuil structural n’est fourni.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', '81 − 37 = +44 kPa; internal pressure is higher. −44 reverses the terms; 118 adds absolute pressures; 2.19 divides pressures and wrongly gives units to a ratio. No structural limit is supplied.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6abfa-0000-4000-8000-000018c6abfa', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Trois indications différentes', 3, 3, 'Une indication « altitude cabine 7 600 ft » est affichée. Quelle grandeur décrit-elle directement ?', 'A “cabin altitude 7,600 ft” indication is displayed. Which quantity does it directly describe?', '["La différence géométrique entre avion et occupants", "L’altitude vraie de l’avion calculée avec le QNH", "La différence entre altitude avion et altitude terrain", "La pression cabine exprimée sur une échelle d’atmosphère standard"]', '["Geometric height difference between aircraft and occupants", "Aircraft true altitude calculated using QNH", "The difference between aircraft altitude and terrain elevation", "Cabin pressure expressed on a standard-atmosphere scale"]', 'La pression cabine exprimée sur une échelle d’atmosphère standard', 'C’est une altitude-pression équivalente. Une différence géométrique ne décrit pas la pression ; le QNH et le terrain appartiennent à d’autres références. Les trois alternatives confondent altitude cabine et position de l’avion. Ni Δp ni hauteur au-dessus du terrain ne peuvent être déduits de ce seul affichage.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'It is an equivalent pressure altitude. A geometric separation does not describe pressure; QNH and terrain belong to different references. All three alternatives confuse cabin altitude with aircraft position. Neither Δp nor terrain clearance follows from this indication alone.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6abfb-0000-4000-8000-000018c6abfb', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Trois indications différentes', 3, 3, 'Cabine/extérieure : 77/41 kPa puis 73/34 kPa. Comment évoluent altitude cabine et Δp ?', 'Cabin/outside: 77/41 kPa, then 73/34 kPa. How do cabin altitude and Δp change?', '["Altitude cabine augmente ; Δp diminue de 3 kPa", "Altitude cabine constante ; Δp augmente de 7 kPa", "Altitude cabine augmente ; Δp augmente de 3 kPa", "Altitude cabine diminue ; Δp augmente de 3 kPa"]', '["Cabin altitude rises; Δp decreases by 3 kPa", "Cabin altitude unchanged; Δp increases by 7 kPa", "Cabin altitude rises; Δp increases by 3 kPa", "Cabin altitude falls; Δp increases by 3 kPa"]', 'Altitude cabine augmente ; Δp augmente de 3 kPa', 'Δp initial = 77 − 41 = 36 ; final = 73 − 34 = 39 : +3 kPa. La pression cabine diminue, donc son altitude augmente. La deuxième option inverse pression/altitude ; la troisième inverse le changement de Δp ; la dernière ignore la baisse cabine et ne suit que l’extérieur. Une hausse du différentiel peut coexister avec une cabine qui monte.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Initial Δp = 77 − 41 = 36; final = 73 − 34 = 39: +3 kPa. Cabin pressure falls, so cabin altitude rises. The second option reverses pressure/altitude; the third reverses differential change; the last ignores cabin-pressure decrease and tracks outside pressure alone. Increasing differential can coexist with rising cabin altitude.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6abfc-0000-4000-8000-000018c6abfc', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Trois indications différentes', 3, 3, 'L’altitude cabine passe de 7 200 à 8 100 ft en 90 s, régulièrement. Quelle indication moyenne et quel sens de pression cabine ?', 'Cabin altitude rises steadily from 7,200 to 8,100 ft in 90 s. What average indication and cabin-pressure trend?', '["+900 ft/min ; pression en baisse", "+600 ft/min ; pression en baisse", "+10 ft/min ; pression en baisse", "−600 ft/min ; pression en hausse"]', '["+900 ft/min; pressure falling", "+600 ft/min; pressure falling", "+10 ft/min; pressure falling", "−600 ft/min; pressure rising"]', '+600 ft/min ; pression en baisse', 'Gain 900 ft, durée 90/60 = 1,5 min : 900/1,5 = +600 ft/min. 10 est en ft/s et non ft/min ; −600 inverse la variation ; 900 traite 90 s comme une minute. La baisse de pression cabine ne chiffre pas à elle seule la variation de Δp, faute de pression extérieure.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Gain 900 ft over 90/60 = 1.5 min: 900/1.5 = +600 ft/min. 10 is ft/s rather than ft/min; −600 reverses the change; 900 treats 90 s as one minute. Falling cabin pressure alone does not quantify Δp change without outside pressure.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6afbe-0000-4000-8000-000018c6afbe', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Réguler le débit de sortie', 3, 3, 'Modèle à volume et température cabine constants : entrée 2,4 kg/s, sortie totale 2,7 kg/s. Quelle tendance initiale ?', 'Constant cabin volume and temperature model: inflow 2.4 kg/s, total outflow 2.7 kg/s. What initial trend?', '["Masse et pression diminuent ; altitude cabine augmente", "Masse et pression augmentent ; altitude cabine diminue", "Pression constante puisque l’alimentation est présente", "Altitude cabine constante puisque le volume est fixe"]', '["Mass and pressure decrease; cabin altitude increases", "Mass and pressure increase; cabin altitude decreases", "Pressure unchanged because supply is present", "Cabin altitude unchanged because volume is fixed"]', 'Masse et pression diminuent ; altitude cabine augmente', 'Bilan = 2,4 − 2,7 = −0,3 kg/s : la masse diminue et, sous les hypothèses données, la pression aussi. La première erreur inverse le bilan ; présence d’alimentation ne signifie pas équilibre ; volume fixe ne signifie pas pression fixe. Sans volume ni température chiffrés, le taux de pression n’est pas calculable.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Balance = 2.4 − 2.7 = −0.3 kg/s: mass falls and, under the stated assumptions, so does pressure. The first error reverses the balance; supply does not mean equilibrium; fixed volume does not mean fixed pressure. Without numerical volume and temperature, pressure rate cannot be calculated.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6afbf-0000-4000-8000-000018c6afbf', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Réguler le débit de sortie', 3, 3, 'Alimentation perdue, fuite persistante. L’outflow valve se ferme réellement, mais la pression cabine continue à baisser. Quel mécanisme explique cette possibilité ?', 'Supply lost, persistent leakage. The outflow valve actually closes, but cabin pressure keeps falling. Which mechanism explains this possibility?', '["La fermeture produit un débit entrant égal aux fuites", "La fermeture impose une altitude cabine constante", "La baisse de pression démontre que la vanne reste ouverte", "La fermeture réduit une sortie sans remplacer l’air perdu"]', '["Closure generates an inflow equal to leakage", "Closure imposes constant cabin altitude", "Falling pressure proves the valve remains open", "Closure reduces one outlet without replacing lost air"]', 'La fermeture réduit une sortie sans remplacer l’air perdu', 'Avec fuite et sans apport, le bilan reste déficitaire même si la sortie contrôlée est fermée. Créer un apport ou imposer une altitude constante attribue à la vanne un rôle de source ; conclure vanne ouverte contredit l’état fourni et néglige la fuite. La tendance ne suffit donc pas à diagnostiquer une panne de vanne.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'With leakage and no supply, mass balance remains negative despite closed controlled outflow. Creating inflow or imposing constant altitude assigns the valve a source role; concluding it is open contradicts the stated condition and ignores leakage. The trend alone cannot diagnose valve failure.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6afc0-0000-4000-8000-000018c6afc0', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Réguler le débit de sortie', 3, 3, 'Ventilation audible et température confortable, mais alerte d’altitude cabine. Quelle comparaison est pertinente pour interpréter l’état ?', 'Audible ventilation and comfortable temperature, but a cabin-altitude alert. Which comparison is relevant to interpreting the state?', '["Altitude avion seule à l’altitude sélectionnée au pilote automatique", "Position commandée de la vanne seule au mode affiché", "Pression/altitude cabine, taux cabine et différentiel aux limites du type", "Température cabine et débit de ventilation au confort attendu"]', '["Aircraft altitude alone against autopilot-selected altitude", "Commanded valve position alone against displayed mode", "Cabin pressure/altitude, cabin rate and differential against type limits", "Cabin temperature and ventilation flow against expected comfort"]', 'Pression/altitude cabine, taux cabine et différentiel aux limites du type', 'Les indications de pression et de tendance évaluent la fonction concernée. Confort et ventilation ne prouvent pas la pression ; altitude avion n’est pas altitude cabine ; commande de vanne n’établit pas son effet ni sa position réelle. L’alerte demande les actions du type, sans attendre une sensation d’inconfort.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Pressure and trend indications assess the relevant function. Comfort and ventilation do not establish pressure; aircraft altitude is not cabin altitude; valve command establishes neither effect nor actual position. The alert calls for type-specific actions without waiting for discomfort.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6b382-0000-4000-8000-000018c6b382', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Respecter les limites de structure', 3, 3, 'Annexe des quatre états : contraintes fictives p cabine ≥ 73 kPa et Δp ≤ 48 kPa, limites incluses. Quelle synthèse respecte les deux contrôles ?

![Dossier](/illustrations/atpl-021-002-pressure-states.svg)', 'Four-state annex: fictional constraints cabin pressure ≥ 73 kPa and Δp ≤ 48 kPa, boundaries included. Which summary respects both checks?

![Dossier](/illustrations/en/atpl-021-002-pressure-states.svg)', '["A/C/D passent ; B échoue car l’avion monte", "A/B/C passent ; D échoue sur la pression cabine", "A/B/D passent ; C échoue parce qu’il atteint 48", "A/B/C/D passent puisque le différentiel reste admissible"]', '["A/C/D pass; B fails because the aircraft climbs", "A/B/C pass; D fails cabin pressure", "A/B/D pass; C fails because it reaches 48", "A/B/C/D pass because differential stays admissible"]', 'A/B/C passent ; D échoue sur la pression cabine', 'Δp A/B/C/D = 79−39 / 79−33 / 76−28 / 72−28 = 40/46/48/44 kPa. C est sur une limite incluse ; D a 72 < 73 malgré Δp admissible. Exclure C traite une limite incluse comme interdite ; tout accepter oublie la pression minimale ; rejeter B confond phase avion et dépassement. Ces seuls contrôles ne valident pas tout le vol.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Δp A/B/C/D = 79−39 / 79−33 / 76−28 / 72−28 = 40/46/48/44 kPa. C is on an included boundary; D has 72 < 73 despite acceptable Δp. Excluding C treats an included boundary as forbidden; accepting all omits minimum pressure; rejecting B confuses aircraft phase with exceedance. These checks alone do not validate the whole flight.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6b383-0000-4000-8000-000018c6b383', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Respecter les limites de structure', 3, 3, 'Nouveau point prévu : extérieur 26 kPa ; cabine minimale 73 kPa ; Δp maximal 48 kPa. Quel intervalle cabine satisfait ces deux contraintes inclusives ?', 'New planned point: outside 26 kPa; minimum cabin pressure 73 kPa; maximum Δp 48 kPa. Which cabin interval meets both inclusive constraints?', '["73 à 74 kPa", "26 à 48 kPa", "73 à 99 kPa", "74 à 121 kPa"]', '["73 to 74 kPa", "26 to 48 kPa", "73 to 99 kPa", "74 to 121 kPa"]', '73 à 74 kPa', 'Borne supérieure = 26 + 48 = 74 ; borne inférieure = 73. 26–48 prend les données extérieure/différentielle pour des pressions cabine ; 99 additionne 26 à 73 au lieu de la limite Δp ; 74–121 déplace les bornes au lieu de croiser les contraintes. L’intervalle est étroit ; le taux de transition reste à vérifier.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Upper bound = 26 + 48 = 74; lower bound = 73. 26–48 treats outside/differential inputs as cabin pressures; 99 adds 26 to 73 instead of the Δp limit; 74–121 shifts bounds instead of intersecting constraints. The interval is narrow; transition rate still needs checking.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('18c6b384-0000-4000-8000-000018c6b384', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Respecter les limites de structure', 3, 3, 'Dans un modèle de soupape de surpression positive, Δp tend à dépasser son plafond et la soupape laisse sortir de l’air. Quelle conséquence explique sa fonction et sa limite ?', 'In a positive-pressure relief model, Δp tends to exceed its ceiling and the valve releases air. Which consequence explains its function and limitation?', '["Réduire la charge différentielle garantit une altitude cabine basse", "Faire sortir de l’air augmente directement la pression cabine", "La soupape impose une pression extérieure plus élevée", "Réduire la charge différentielle peut augmenter l’altitude cabine"]', '["Reducing differential loading guarantees low cabin altitude", "Releasing air directly increases cabin pressure", "The valve imposes higher outside pressure", "Reducing differential loading may raise cabin altitude"]', 'Réduire la charge différentielle peut augmenter l’altitude cabine', 'Une perte de masse d’air tend à abaisser la pression cabine, donc Δp et à élever l’altitude cabine. Protection structurale ne garantit pas protection physiologique ; la troisième proposition inverse le bilan ; la dernière attribue à la soupape une action sur l’atmosphère extérieure. Le débit entrant et la régulation influencent la réponse réelle.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Losing air mass tends to lower cabin pressure and Δp and raise cabin altitude. Structural protection does not guarantee physiological protection; the third option reverses the balance; the last gives the valve control over outside atmosphere. Inflow and regulation affect actual response.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('000fbc34-0000-4000-8000-0000000fbc34', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Respecter les limites de structure', 3, 3, 'Cabine 62 kPa, extérieur 67 kPa ; différentiel minimal fictif −3 kPa. Quelle conclusion de signe et de limite ?', 'Cabin 62 kPa, outside 67 kPa; fictional minimum differential −3 kPa. Which sign and limit conclusion?', '["Δp = −5 kPa ; acceptable car inférieur à −3", "Δp = −2 kPa ; différentiel dans la plage", "Δp = −5 kPa ; limite négative dépassée de 2 kPa", "Δp = +5 kPa ; seule la limite positive compte"]', '["Δp = −5 kPa; acceptable because below −3", "Δp = −2 kPa; differential within the band", "Δp = −5 kPa; negative limit exceeded by 2 kPa", "Δp = +5 kPa; only positive limit matters"]', 'Δp = −5 kPa ; limite négative dépassée de 2 kPa', '62 − 67 = −5, inférieur au minimum −3 : dépassement de 2 kPa vers le négatif, charge nette vers l’intérieur. +5 inverse la référence ; « inférieur donc acceptable » applique une borne maximale à une borne minimale ; −2 confond écart à la limite et différentiel. Une protection négative vise à réduire cette différence, sans fournir ici une procédure de porte.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', '62 − 67 = −5, below the minimum −3: a 2 kPa exceedance in the negative direction, with inward net loading. +5 reverses the reference; “lower therefore acceptable” treats a minimum as a maximum; −2 confuses distance from limit with differential. Negative-pressure protection aims to reduce this difference, without supplying a door procedure here.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00103094-0000-4000-8000-000000103094', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Surveiller et réagir', 3, 3, 'Entre C et D de l’annexe, avion en palier et pression extérieure constante. Quelle tendance et quelle limite de diagnostic ?

![Dossier](/illustrations/atpl-021-002-pressure-states.svg)', 'Between C and D in the annex, the aircraft is level and outside pressure constant. Which trend and diagnostic limit?

![Dossier](/illustrations/en/atpl-021-002-pressure-states.svg)', '["Altitude avion doit monter ; fuite cabine exclue", "Altitude cabine augmente ; cause de la baisse de pression non identifiée", "Altitude cabine diminue ; vanne ouverte prouvée", "Altitude cabine constante ; Δp suffit à décrire les occupants"]', '["Aircraft must climb; cabin leakage excluded", "Cabin altitude rises; cause of pressure loss not identified", "Cabin altitude falls; open valve proven", "Cabin altitude unchanged; Δp fully describes occupants"]', 'Altitude cabine augmente ; cause de la baisse de pression non identifiée', 'Cabine 76→72 kPa : altitude cabine en hausse ; Δp 48→44 kPa. La première alternative inverse pression/altitude et invente une cause ; la suivante ignore la pression cabine ; la dernière contredit le palier fourni. Fuite, alimentation et régulation restent à examiner selon la procédure ; le différentiel moins élevé ne signifie pas amélioration de la cabine.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Cabin 76→72 kPa means rising cabin altitude; Δp falls 48→44 kPa. The first alternative reverses pressure/altitude and invents a cause; the next ignores cabin pressure; the last contradicts stated level flight. Leakage, supply and regulation still need procedural assessment; lower differential does not mean a better cabin state.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00103095-0000-4000-8000-000000103095', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Surveiller et réagir', 3, 3, 'Alarme cabine confirmée et altitude cabine en hausse. La procédure d’exercice impose d’abord protection oxygène de l’équipage et maîtrise de la trajectoire, puis la suite de la checklist. Quelle stratégie respecte cette priorité ?', 'Confirmed cabin warning and rising cabin altitude. The exercise procedure requires crew oxygen protection and flight-path control first, then the remaining checklist. Which strategy follows that priority?', '["Exécuter les actions initiales puis examiner la cause avec la checklist", "Identifier d’abord la pièce défaillante pour choisir la protection", "Attendre un inconfort avant d’appliquer les actions initiales", "Traiter seulement Δp tant que sa limite structurale est respectée"]', '["Perform initial actions, then assess the cause with the checklist", "First identify the failed component to choose protection", "Wait for discomfort before performing initial actions", "Address only Δp while its structural limit is respected"]', 'Exécuter les actions initiales puis examiner la cause avec la checklist', 'Le critère et la priorité sont fournis : protéger puis poursuivre la procédure. Chercher la cause d’abord retarde la barrière ; attendre un ressenti remplace l’alarme confirmée par un indice moins fiable ; Δp structurel ne renseigne pas seul sur l’altitude cabine. Le dossier n’autorise pas à improviser une altitude de descente ni un réglage d’oxygène.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'The criterion and priority are supplied: protect, then continue the procedure. Cause-first delays the barrier; waiting for symptoms replaces a confirmed warning with less reliable evidence; structural Δp alone does not establish cabin altitude. The dossier does not authorise inventing a descent altitude or oxygen setting.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00103096-0000-4000-8000-000000103096', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Surveiller et réagir', 3, 3, 'Projet de montée : pression extérieure prévue 23 kPa. Le dossier impose p cabine ≥ 73 kPa et Δp ≤ 48 kPa. Quelle conclusion avant de retenir cet état ?', 'Planned climb: predicted outside pressure 23 kPa. The dossier requires cabin pressure ≥ 73 kPa and Δp ≤ 48 kPa. What conclusion is required before accepting that state?', '["Cabine 73 satisfait les deux puisque sa pression minimale est respectée", "Cabine 71 satisfait les deux puisque Δp vaut 48", "Cabine 72, moyenne des bornes, satisfait les deux", "Aucun réglage ne satisfait les deux : plafond cabine 71 < 73"]', '["Cabin 73 meets both because minimum pressure is respected", "Cabin 71 meets both because Δp is 48", "Cabin 72, the mean of the bounds, meets both", "No setting meets both: cabin ceiling 71 < 73"]', 'Aucun réglage ne satisfait les deux : plafond cabine 71 < 73', 'Le différentiel impose p cabine ≤ 23 + 48 = 71, incompatible avec ≥73. À 73, Δp = 50, trop élevé ; à 71, pression cabine insuffisante ; à 72, les deux critères échouent (72<73 et 49>48). Il faut revoir le profil et les contraintes opérationnelles, pas faire une moyenne de limites incompatibles.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', 'Differential requires cabin pressure ≤ 23 + 48 = 71, incompatible with ≥73. At 73, Δp = 50 is too high; at 71, cabin pressure is insufficient; at 72, both fail (72<73 and 49>48). Revise the profile and operational constraints rather than averaging incompatible limits.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('00103097-0000-4000-8000-000000103097', '11ce5bdb-0000-4000-8000-000011ce5bdb', 'ATPL', 'aircraft_general', 'aircraft_general', 'Surveiller et réagir', 3, 3, 'Au sol, Δp = +0,8 kPa sur un panneau plan de 1,6 m². Le dossier interdit l’ouverture avant confirmation de dépressurisation selon la procédure. Quel effort théorique et quelle conclusion ?', 'On the ground, Δp = +0.8 kPa over a flat 1.6 m² panel. The dossier prohibits opening before procedural confirmation of depressurisation. What theoretical force and conclusion?', '["1 280 N vers l’intérieur ; ouverture autorisée par le signe", "0 N au sol ; ouverture autorisée après atterrissage", "1 280 N vers l’extérieur ; dépressurisation à confirmer", "1,28 N vers l’extérieur ; pression résiduelle négligeable"]', '["1,280 N inward; sign permits opening", "0 N on the ground; landing permits opening", "1,280 N outward; depressurisation requires confirmation", "1.28 N outward; residual pressure negligible"]', '1 280 N vers l’extérieur ; dépressurisation à confirmer', '0,8 kPa = 800 Pa ; 800 × 1,6 = 1 280 N vers l’extérieur. 1,28 oublie le facteur 1 000 ; vers l’intérieur inverse le signe ; zéro suppose que l’atterrissage annule la pression résiduelle. Le calcul ne donne pas l’effort aux verrous d’une vraie porte et n’autorise pas son ouverture : suivre le contrôle fourni.

![ATPL_021_002](/illustrations/atpl-021-002.svg)', '0.8 kPa = 800 Pa; 800 × 1.6 = 1,280 N outward. 1.28 omits the factor 1,000; inward reverses sign; zero assumes landing removes residual pressure. This calculation does not give actual door-lock forces or permit opening: follow the supplied check.

![ATPL_021_002](/illustrations/en/atpl-021-002.svg)', '["ATPL", "exam-mcq", "exam-subject:021"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Clairances et boucle de collationnement', 'Clearances and the readback loop', '**Objectif :** L’élève peut reconstruire les instructions applicables à son avion, comparer clairance, collationnement et exécution, puis formuler une clarification ou une impossibilité en conservant les limites de l’autorisation.

## Identifier le destinataire

![ATPL_090_001](/illustrations/atpl-090-001.svg)

Avant une émission, écouter pour éviter de couper une transmission. Vérifier que la clairance concerne son indicatif, particulièrement lorsque deux indicatifs se ressemblent. Une transmission partiellement entendue ne doit pas être reconstruite à partir de ce que l’on attendait : demander la répétition du passage manquant. Employer la phraséologie publiée et une parole claire ; ce chapitre travaille la compréhension, sans remplacer un entraînement oral.

### Tenir un état des instructions
Préparer une grille mentale ou écrite : destinataire, route/cap, niveau, vitesse, calage, code et canal. Une instruction ultérieure remplace les éléments qu''elle modifie ; ne pas recopier tous les éléments d''un message adressé à un autre avion. Une donnée masquée reste inconnue même si elle paraît prévisible.

Exemple fictif : AER321 a reçu cap 250, 4 000 ft, 170 kt. AER312 reçoit ensuite cap 280. Le cap d''AER321 reste 250 : la dernière valeur entendue sur la fréquence n''est pas nécessairement sa dernière instruction. Si seul le destinataire est masqué, faire lever le doute avant d''attribuer la nouvelle instruction. L''abréviation d''un indicatif d''immatriculation peut être initiée par le sol dans les conditions SERA ; un indicatif exploitant + numéro de vol comme AER321 ne s''abrège pas.

## Collationner les éléments de sécurité

SERA.8015(e) impose le collationnement des clairances de route et des autorisations ou instructions relatives aux pistes, notamment entrée, traversée et maintien avant piste. Sont aussi concernés piste en service, calage altimétrique, code SSR, nouveau canal de communication, niveau, cap, vitesse et niveau de transition. Un simple accusé de réception ne remplace pas ces éléments. Inclure son indicatif selon la procédure de radiotéléphonie ; le contrôleur écoute et corrige les écarts.

### Détecter omission et substitution
Exemple écrit : « AER321, cap 250, maintenez 4 000 ft, QNH 1014, code 4251 ». Réponse analysée : « Cap 250, maintenons 4 000 ft, QNH 1041, AER321 ». Deux défauts distincts : QNH substitué et code omis. Un contrôle qui ne vérifie que le nombre d''éléments peut manquer la substitution ; un contrôle qui ne compare que les valeurs présentes peut manquer l''omission. La boucle doit permettre de corriger les deux.

ROGER accuse réception sans répéter les valeurs ; WILCO n''est pas un substitut au collationnement requis. STANDBY n''accorde aucune demande en attente. Les nombres écrits dans les exercices ne dispensent pas de la prononciation réglementaire en entraînement oral.

### Comparer trois traces
L’instruction reçue, la réponse émise et le réglage effectué sont trois traces distinctes. Un réglage juste ne répare pas une valeur mal collationnée : le contrôleur a entendu autre chose. Inversement, un collationnement fidèle ne prouve pas que le sélecteur affiche la bonne valeur. Vérifier chaque paramètre et chaque action dans les trois traces ; un élément absent du collationnement n’est pas la même erreur qu’une valeur substituée au réglage.

## Fermer la boucle

Exemple pédagogique, hors phraséologie complète : AER123 reçoit cap 270, maintien 3 000 ft, QNH 1016. Son collationnement indique par erreur 2 000 ft. Le contrôleur doit corriger cet écart ; le pilote doit comprendre et collationner la correction. Une absence de correction entendue ne justifie pas de conserver un doute. En cas de clairance impossible à respecter, informer l’ATC et demander une solution adaptée, sans accepter silencieusement.

### Corriger sans perdre les éléments inchangés
Reprendre le cas AER321 : cap 250, 4 000 ft, 170 kt. Puis « cap 260, correction, cap 270 ». Le cap corrigé est 270 ; niveau et vitesse ne sont pas modifiés par cette seule correction. Un collationnement « cap 260 » conserve une version explicitement corrigée. Une correction du contrôleur doit être comprise et répétée ; s''il manque la valeur corrigée, demander sa répétition.

**Travail sans les réponses :** noter les trois paramètres, barrer uniquement ceux qui changent, puis relire l''état obtenu. Ensuite analyser le dialogue dans les QCM avec de nouveaux indicatifs et chiffres. Ne pas confondre l''état autorisé avec l''état réel de l''avion : le premier décrit l''instruction, le second exige surveillance et exécution.

### Un désaccord reçu ne fournit pas la valeur manquante
Dans une correction de collationnement, « NÉGATIF, JE RÉPÈTE » (NEGATIVE, I SAY AGAIN) annonce la version correcte qui suit ; « RÉPÉTEZ » (SAY AGAIN) demande une répétition. Si la version correcte est masquée, on sait qu’il y a un écart sans connaître sa résolution. Noter séparément la dernière instruction confirmée et la modification à clarifier ; demander la partie manquante sans présenter la valeur rejetée comme confirmée. La tenue de cette trace ne remplace pas le pilotage ni la prise en compte d’une urgence réelle.

## Distinguer les autorisations

Une autorisation de roulage vers un point d’attente ne constitue pas une autorisation de traverser la piste. Une clairance d’approche ne constitue pas une autorisation d’atterrir. Préparer le changement de fréquence, vérifier le canal assigné et établir le contact requis. Si le contact échoue, appliquer les procédures de communication et de panne pertinentes ; ne pas inventer une nouvelle clairance. Le pilote reste responsable de la conduite sûre du vol.

### Identifier une limite, une condition et une impossibilité
« Roulez point d''attente piste 18 » ne décrit pas une traversée ; « alignez-vous et attendez » n''autorise pas le décollage. Lorsqu''une clairance conditionnelle est utilisée selon les règles applicables, sa condition fait partie de son sens : identifier le trafic concerné et conserver cette condition au collationnement. Une condition non comprise ne doit pas devenir une autorisation inconditionnelle.

**Cas de contrainte :** une vitesse demandée est sous la vitesse minimale applicable à la configuration donnée. Informer l''ATC avec UNABLE, la raison et une valeur réalisable proposée ; ne pas accepter puis improviser une autre vitesse en silence. Si un changement de canal échoue, rechercher le contact selon les procédures prévues, en conservant la distinction entre communication et clairance. La charge de travail ne justifie pas de transformer une supposition en donnée confirmée.

### Une demande reste une demande
Une consigne de l’exploitation ou une préférence du client peut conduire à demander une autre route ; elle ne modifie pas la clairance ATC. De même, une proposition de vitesse réalisable reste à traiter avec l’ATC : le fait de la transmettre ne la rend pas assignée. Séparer ce qui est souhaité, faisable et autorisé évite qu’une pression d’horaire devienne une permission supposée. Les contraintes de sécurité et les procédures applicables restent à vérifier.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 090 comporte 34 questions en 60 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [EASA SERA.8015 — clairances et collationnement](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888)
- [Référence pédagogique vérifiée](https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf)
- [EASA SERA — procédures vocales, indicatifs et corrections (section 14)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9832)

**Support de révision ATPL(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can reconstruct the instructions applicable to their aircraft, compare clearance, readback and execution, then communicate uncertainty or inability while preserving clearance limits.

## Identify the addressee

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)

Listen before transmitting to avoid interrupting another transmission. Check that the clearance addresses your callsign, particularly when similar callsigns share the frequency. Do not reconstruct a partly heard transmission from what you expected: request repetition of the missing part. Use published phraseology and clear speech; this chapter practises comprehension and does not replace oral training.

### Maintain an instruction state
Use a mental or written grid: addressee, route/heading, level, speed, setting, code and channel. A later instruction replaces the items it amends; do not copy items from another aircraft''s message. A blocked item remains unknown even when predictable.

Fictional example: AER321 has heading 250, 4,000 ft and 170 kt. AER312 then receives heading 280. AER321 keeps 250: the latest number heard is not necessarily its latest instruction. If only the addressee is blocked, resolve that uncertainty before assigning the amendment. Ground may initiate a registration abbreviation under SERA conditions; an operator-plus-flight-number callsign such as AER321 is not abbreviated.

## Read back safety-related elements

SERA.8015(e) requires readback of route clearances and runway clearances or instructions, including entry, crossing and holding short. The runway in use, altimeter setting, SSR code, newly assigned communication channel, level, heading, speed and transition level are also included. A simple acknowledgement does not replace these elements. Include your callsign in accordance with radiotelephony procedure; the controller listens and corrects discrepancies.

### Detect omission and substitution
Written example: “AER321, heading 250, maintain 4,000 ft, QNH 1014, squawk 4251”. Analysed reply: “Heading 250, maintaining 4,000 ft, QNH 1041, AER321”. Two defects: substituted QNH and omitted code. Counting items alone may miss substitution; comparing only stated values may miss omission. The loop must repair both.

ROGER acknowledges receipt without repeating values; WILCO does not substitute for required readback. STANDBY grants no pending request. Printed numbers do not replace prescribed pronunciation in oral practice.

### Compare three records
The received instruction, transmitted reply and actual selection are separate records. A correct selection does not repair an incorrect readback: the controller heard something else. Conversely, accurate readback does not prove that the selector shows the correct value. Check each parameter and action across all three records; an item missing from readback is a different error from a substituted selection.

## Close the loop

Training example, not complete phraseology: AER123 receives heading 270, maintain 3,000 ft, QNH 1016. Its readback incorrectly states 2,000 ft. The controller must correct the discrepancy; the pilot must understand and read back the correction. Not hearing a correction does not resolve an existing doubt. If unable to comply with a clearance, inform ATC and request a suitable alternative rather than silently accepting.

### Correct without losing unchanged items
Return to AER321: heading 250, 4,000 ft, 170 kt. Then “heading 260, correction, heading 270”. Corrected heading is 270; this correction alone does not change level or speed. Reading back 260 retains a version explicitly corrected. An ATC correction must be understood and read back; request repetition if its value is missing.

**Work before seeing answers:** record the three parameters, cross out only amended ones and read the resulting state. Then analyse MCQ exchanges with new callsigns and numbers. Distinguish the cleared state from actual aircraft state: the first describes instructions, the second needs monitoring and execution.

### Hearing disagreement does not supply the missing value
In a readback correction, “NEGATIVE, I SAY AGAIN” introduces the correct version that follows; “SAY AGAIN” requests repetition. If the correct version is blocked, the discrepancy is known but its resolution is not. Record the last confirmed instruction separately from the amendment awaiting clarification; request the missing part without presenting the rejected value as confirmed. Keeping this record does not replace aircraft control or responding to an actual emergency.

## Distinguish authorisations

Taxi clearance to a holding point is not clearance to cross the runway. Approach clearance is not landing clearance. Prepare a frequency change, verify the assigned channel and establish the required contact. If contact fails, apply the relevant communication and failure procedures; do not invent a new clearance. The pilot remains responsible for safe conduct of the flight.

### Identify a limit, condition and inability
“Taxi holding point runway 18” does not clear a crossing; “line up and wait” does not clear take-off. Where conditional clearance is used under applicable rules, the condition is part of its meaning: identify the relevant traffic and retain the condition in readback. An unclear condition must not become unconditional permission.

**Constraint case:** an assigned speed is below the applicable minimum for the stated configuration. Report UNABLE, the reason and a proposed achievable value rather than accepting and silently using another speed. If a channel change fails, seek contact under the prescribed procedures while keeping communication separate from clearance. Workload does not turn an assumption into confirmed information.

### A request remains a request
An operations message or customer preference may prompt a route request; it does not amend an ATC clearance. Likewise, a proposed achievable speed still needs to be resolved with ATC: transmitting it does not make it assigned. Separating what is desired, feasible and cleared prevents schedule pressure from becoming assumed permission. Safety constraints and applicable procedures still need checking.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 090 has 34 questions in 60 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888)
- [Reference 4](https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf)
- [Reference 5](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9832)

**ATPL(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 45, '["ATPL", "mcq-four-options"]', '["L’élève peut reconstruire les instructions applicables à son avion, comparer clairance, collationnement et exécution, puis formuler une clarification ou une impossibilité en conservant les limites de l’autorisation."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e85f959-0000-4000-8000-00003e85f959', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Identifier le destinataire', 3, 3, 'AER684 a quitté le cap 195 pour le cap 205 sur instruction ATC. Le message suivant, clairement reçu, est « AER648, cap 225 ». Quel cap reste assigné à AER684 ?', 'AER684 changed from heading 195 to 205 on ATC instruction. The next clearly received message is “AER648, heading 225”. Which heading remains assigned to AER684?', '["205, dernière instruction adressée à AER684", "225, dernière valeur entendue sur la fréquence", "225, après collationnement sous l’indicatif AER684", "195, retour à l’instruction précédant le cap 205"]', '["205, latest instruction addressed to AER684", "225, latest value heard on the frequency", "225, after reading back with callsign AER684", "195, reverting to the instruction preceding 205"]', '205, dernière instruction adressée à AER684', '205 reste assigné : AER648 est un autre destinataire. Choisir 225 parce qu’il est récent confond fréquence et destinataire ; le collationner sous son propre indicatif ne transfère pas l’instruction. Revenir à 195 réactive une instruction déjà remplacée. Aucun nouveau cap pour AER684 ne figure dans ce message.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', '205 remains assigned: AER648 is another addressee. Choosing 225 because it is recent confuses frequency with addressee; reading it back under your own callsign does not transfer the instruction. Reverting to 195 revives a superseded instruction. This message contains no new heading for AER684.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e85f95a-0000-4000-8000-00003e85f95a', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Identifier le destinataire', 3, 3, 'AER684 reçoit « cap 200, descendez [masqué], QNH 1006 ». Le briefing prévoyait 6 500 ft ; le trafic précédent a reçu 4 500 ft. Quel message restitue les éléments connus sans inventer le niveau ?', 'AER684 receives “heading 200, descend [blocked], QNH 1006”. The briefing expected 6,500 ft; preceding traffic received 4,500 ft. Which message preserves known items without inventing the level?', '["Cap 200, descendons 6 500 ft, QNH 1006, AER684", "Cap 200, descendons 4 500 ft, QNH 1006, AER684", "Cap 200, descente commencée, répétez le niveau, QNH 1006, AER684", "Cap 200, QNH 1006, répétez le niveau de descente, AER684"]', '["Heading 200, descending 6,500 ft, QNH 1006, AER684", "Heading 200, descending 4,500 ft, QNH 1006, AER684", "Heading 200, descent started, say again level, QNH 1006, AER684", "Heading 200, QNH 1006, say again descent level, AER684"]', 'Cap 200, QNH 1006, répétez le niveau de descente, AER684', 'Demander le niveau manquant permet de compléter le collationnement sans substituer une attente à une donnée. 6 500 ft vient du briefing, non de la clairance ; 4 500 ft appartient à un autre avion. Commencer une descente avec une limite inconnue ne résout pas cette absence. Le dossier ne permet pas de déterminer le niveau voulu.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'Requesting the missing level allows readback to be completed without substituting an expectation for a received value. 6,500 ft comes from the briefing, not clearance; 4,500 ft belongs to another aircraft. Starting descent with an unknown limit does not resolve the omission. The intended level cannot be determined from this dossier.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e85f95b-0000-4000-8000-00003e85f95b', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Identifier le destinataire', 3, 3, 'AER684, autorisé au FL080, demande FL100. L’ATC répond STANDBY. AER648 est ensuite autorisé au FL120. Quelle trace représente correctement la situation d’AER684 ?', 'AER684, cleared at FL080, requests FL100. ATC replies STANDBY. AER648 is subsequently cleared to FL120. Which record correctly represents AER684’s situation?', '["FL120 autorisé ; FL100 remplacé par la séquence ATC", "FL080 autorisé ; demande de FL100 considérée refusée", "FL080 autorisé ; FL100 demandé, réponse en attente", "FL100 autorisé ; FL080 devient le niveau précédent"]', '["FL120 cleared; FL100 replaced by the ATC sequence", "FL080 cleared; FL100 request recorded as denied", "FL080 cleared; FL100 requested, response pending", "FL100 cleared; FL080 becomes the previous level"]', 'FL080 autorisé ; FL100 demandé, réponse en attente', 'STANDBY laisse la demande en attente : FL080 reste l’instruction applicable. Inscrire FL100 comme autorisé confond demande et accord ; inscrire FL120 attribue la clairance d’AER648 au mauvais avion. Enregistrer un refus confond attente et réponse négative. Aucun délai automatique d’acceptation n’est établi.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'STANDBY leaves the request pending: FL080 remains the applicable instruction. Recording FL100 as cleared confuses request with approval; recording FL120 assigns AER648’s clearance to the wrong aircraft. Recording denial confuses waiting with a negative response. No automatic acceptance delay is established.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e85fd1d-0000-4000-8000-00003e85fd1d', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Instruction : cap 230, maintenez 5 000 ft, QNH 1008, AER452. Quel collationnement est complet et fidèle ?', 'Instruction: heading 230, maintain 5,000 ft, QNH 1008, AER452. Which readback is complete and accurate?', '["Cap 230, QNH 1008, AER452", "Cap 230, maintenons 5 000 ft, QNH 1008, AER452", "Cap 230, maintenons 5 000 ft, AER452", "Cap 230, maintenons 5 000 ft, QNH 1018, AER452"]', '["Heading 230, QNH 1008, AER452", "Heading 230, maintaining 5,000 ft, QNH 1008, AER452", "Heading 230, maintaining 5,000 ft, AER452", "Heading 230, maintaining 5,000 ft, QNH 1018, AER452"]', 'Cap 230, maintenons 5 000 ft, QNH 1008, AER452', 'Comparer présence et valeur de chaque élément. Deux réponses omettent calage ou niveau ; une autre remplace 1008 par 1018. La bonne identification seule ne rend pas ces réponses complètes.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'Check both presence and value of every item. Two replies omit setting or level; another substitutes 1018 for 1008. Correct identification alone does not make them complete.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e85fd1e-0000-4000-8000-00003e85fd1e', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Code assigné 4621. Le pilote sélectionne 4621 mais annonce 4612. Quel écart reste à traiter ?', 'Assigned squawk 4621. The pilot selects 4621 but reads back 4612. What discrepancy remains?', '["Le code collationné doit être corrigé à 4621", "Aucun puisque le code sélectionné est correct", "Changer la sélection à 4612 pour l''accorder au message", "Attendre le prochain contact pour répéter le code 4621"]', '["The read-back code must be corrected to 4621", "None because the selected code is correct", "Select 4612 to match the reply", "Wait until the next contact to repeat squawk 4621"]', 'Le code collationné doit être corrigé à 4621', 'Le réglage 4621 respecte l’instruction, mais l’ATC a entendu 4612 : corriger le collationnement maintenant. « Aucun écart » confond exécution et communication ; sélectionner 4612 alignerait l’action sur une erreur verbale ; attendre le prochain contact laisse la boucle actuelle ouverte. Rien dans ce dossier n’établit une panne du transpondeur.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'Selection 4621 matches the instruction, but ATC heard 4612: correct the readback now. “No discrepancy” confuses execution with communication; selecting 4612 would align the action with a verbal error; waiting for the next contact leaves the current loop open. This dossier does not establish transponder failure.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e85fd1f-0000-4000-8000-00003e85fd1f', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'L’ATC assigne le canal 128.305 ; le pilote collationne 128.350 et l’a présélectionné. Le transfert n’a pas encore eu lieu. Quelle suite ferme les deux écarts ?', 'ATC assigns channel 128.305; the pilot reads back 128.350 and has preselected it. Transfer has not occurred yet. Which sequence closes both discrepancies?', '["Corriger la sélection à 128.305, puis transférer sans corriger la réponse", "Répéter 128.350 pour confirmer la présélection, puis établir le contact", "Collationner 128.305, puis transférer sur le canal déjà présélectionné", "Corriger le collationnement et la sélection à 128.305, puis établir le contact"]', '["Correct selection to 128.305, then transfer without correcting the reply", "Repeat 128.350 to confirm preselection, then establish contact", "Read back 128.305, then transfer on the already preselected channel", "Correct readback and selection to 128.305, then establish contact"]', 'Corriger le collationnement et la sélection à 128.305, puis établir le contact', 'L’instruction fournit la référence : 128.305. Corriger seulement le réglage laisse l’ATC avec un collationnement erroné ; répéter 128.350 prend la présélection pour autorité ; corriger seulement la parole laisse un mauvais canal prêt à être activé. Après cohérence des deux traces, établir le contact requis. Le choix correct ne prouve pas encore que la liaison fonctionne.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'The instruction supplies the reference: 128.305. Correcting selection alone leaves ATC with an incorrect readback; repeating 128.350 treats preselection as authority; correcting speech alone leaves the wrong channel ready for activation. Once both records agree, establish the required contact. Correct selection does not yet prove that communication works.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e85fd20-0000-4000-8000-00003e85fd20', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Au roulage, l’ATC dit « AER684, via B, maintenez avant piste 27 ». Le pilote répond « via B, traversons 27, AER684 ». Il est encore avant le point d’attente ; aucun autre message ATC. Quelle suite rétablit le sens de l’instruction ?', 'While taxiing, ATC says “AER684, via B, hold short runway 27”. The pilot replies “via B, crossing 27, AER684”. The aircraft is still before the holding point; no further ATC message. Which sequence restores the instruction’s meaning?', '["Annoncer « alignons 27 » ; attendre sur la piste avant tout décollage", "Répéter « via B, traversons 27 » ; entrer si aucune correction ne vient", "Corriger « via B, maintenons avant 27 » ; respecter le point d’attente", "Confirmer « piste 27 » ; poursuivre la traversée déjà collationnée"]', '["Report “lining up 27”; wait on the runway before taking off", "Repeat “via B, crossing 27”; enter if no correction is heard", "Correct to “via B, holding short 27”; respect the holding point", "Confirm “runway 27”; continue the crossing already read back"]', 'Corriger « via B, maintenons avant 27 » ; respecter le point d’attente', 'L’erreur porte sur l’action autorisée : maintien avant piste remplacé par traversée. Répéter seulement le numéro ne répare pas le verbe ; l’alignement est une autre entrée non autorisée ; le silence après une réponse erronée ne crée pas une permission. Corriger et respecter le point d’attente ferme la boucle sans empiéter sur la piste. Une éventuelle traversée exigerait une autorisation appropriée.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'The error concerns the authorised action: hold short was replaced with crossing. Repeating the number alone does not repair the verb; line-up is another unauthorised entry; silence after an incorrect reply does not create permission. Correcting and respecting the holding point closes the loop without entering the runway. A later crossing would require appropriate clearance.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e8600e2-0000-4000-8000-00003e8600e2', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'État initial AER684 : cap 095, 5 500 ft, 165 kt. L’ATC lui dit de monter à 6 500 ft, puis donne cap 145 et 155 kt à AER648. AER684 demande direct LUMET ; réponse STANDBY. L’ATC lui assigne ensuite cap 105. Quel état retenir ? LUMET est un point fictif ; aucun autre changement.', 'Initial AER684 state: heading 095, 5,500 ft, 165 kt. ATC instructs it to climb to 6,500 ft, then assigns heading 145 and 155 kt to AER648. AER684 requests direct LUMET; reply STANDBY. ATC then assigns it heading 105. Which state applies? LUMET is fictional; no other amendments.', '["Direct LUMET / 6 500 ft / 165 kt ; cap 105 écarté", "Cap 105 / 6 500 ft / 165 kt ; direct en attente", "Cap 105 / 5 500 ft / 165 kt ; direct en attente", "Cap 105 / 6 500 ft / 155 kt ; direct en attente"]', '["Direct LUMET / 6,500 ft / 165 kt; heading 105 discarded", "Heading 105 / 6,500 ft / 165 kt; direct request pending", "Heading 105 / 5,500 ft / 165 kt; direct request pending", "Heading 105 / 6,500 ft / 155 kt; direct request pending"]', 'Cap 105 / 6 500 ft / 165 kt ; direct en attente', 'Suivre chaque destinataire et chaque paramètre : AER684 reçoit 6 500 ft puis cap 105 ; sa vitesse 165 n’est pas modifiée. 5 500 omet la montée ; 155 importe la vitesse d’AER648 ; direct LUMET transforme une demande en clairance malgré STANDBY. Le tableau décrit les instructions, pas l’altitude déjà atteinte ni la trajectoire réelle.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'Track addressee and parameter: AER684 receives 6,500 ft and then heading 105; its speed 165 is unchanged. 5,500 misses the climb; 155 imports AER648’s speed; direct LUMET turns a request into clearance despite STANDBY. This record describes instructions, not the altitude already reached or actual flight path.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e8600e3-0000-4000-8000-00003e8600e3', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'Dossier : l’ATC assigne cap 165, QNH 1020 et canal 134.080. Le pilote collationne « QNH 1020, 134.080, AER684 ». Les sélecteurs affichent cap 165, QNH 1020 et canal présélectionné 134.800. Quels écarts restent à fermer avant transfert ?', 'Dossier: ATC assigns heading 165, QNH 1020 and channel 134.080. The pilot reads back “QNH 1020, 134.080, AER684”. Selectors show heading 165, QNH 1020 and preselected channel 134.800. Which discrepancies remain before transfer?', '["Cap omis dans la réponse ; canal incorrect au sélecteur", "Cap omis dans la réponse ; canal incorrect dans la réponse", "Cap correctement collationné ; canal incorrect au sélecteur", "Cap omis dans la réponse ; canal validé par la réponse"]', '["Heading omitted from reply; incorrect channel selection", "Heading omitted from reply; incorrect channel in reply", "Heading correctly read back; incorrect channel selection", "Heading omitted from reply; channel validated by reply"]', 'Cap omis dans la réponse ; canal incorrect au sélecteur', 'Comparer séparément instruction/réponse et instruction/réglage. Le cap 165 est réglé mais absent de la réponse ; le canal est correctement répété, mais 134.800 remplace 134.080 au sélecteur. Dire « canal incorrect dans la réponse » localise mal l’erreur ; dire « cap collationné » confond sélecteur et parole ; valider le canal par la seule réponse ignore le réglage. Le QNH ne présente aucun écart documenté.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'Compare instruction/reply separately from instruction/selection. Heading 165 is selected but missing from the reply; the channel was correctly repeated, but 134.800 replaces 134.080 on the selector. “Incorrect channel in reply” mislocates the error; “heading read back” confuses selection with speech; validating the channel from the reply alone ignores selection. No QNH discrepancy is documented.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('3e8600e4-0000-4000-8000-00003e8600e4', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'Mise en situation de transport à la demande : un client insiste pour arriver plus tôt. Dans la configuration imposée pour cet exercice, la vitesse minimale est 142 kt ; l’ATC demande 135 kt pour séquencement. 145 kt est réalisable, sans changement de configuration possible maintenant. Quel message distingue contrainte et proposition ?', 'On-demand transport scenario: a customer presses for an earlier arrival. In the configuration fixed for this exercise, minimum speed is 142 kt; ATC requests 135 kt for sequencing. 145 kt is achievable, with no configuration change available now. Which message distinguishes constraint from proposal?', '["Maintenons 145, minimum 142 ; 145 accepté, AER684", "Réduisons 135, minimum 142 ; demanderons 145 ensuite, AER684", "ROGER 135, minimum 142 ; attendons vos instructions, AER684", "UNABLE 135, minimum 142 ; demandons 145 kt, AER684"]', '["Maintaining 145, minimum 142; 145 accepted, AER684", "Reducing 135, minimum 142; will request 145 later, AER684", "ROGER 135, minimum 142; awaiting instructions, AER684", "UNABLE 135, minimum 142; request 145 kt, AER684"]', 'UNABLE 135, minimum 142 ; demandons 145 kt, AER684', '135 est inférieur au minimum fourni : annoncer UNABLE, donner la contrainte et proposer 145 permet à l’ATC de chercher une autre solution. « 145 accepté » transforme une proposition en accord ; « réduisons 135 » annonce une action incompatible avec la limite ; ROGER accuse réception sans exprimer clairement l’impossibilité ni résoudre l’instruction. 145 est faisable dans le dossier, pas encore assigné. Ni l’horaire ni cette proposition ne prouvent la compatibilité avec le trafic ; aucune urgence n’est décrite.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', '135 is below the supplied minimum: stating UNABLE, giving the constraint and proposing 145 lets ATC seek another solution. “145 accepted” turns a proposal into agreement; “reducing 135” announces action incompatible with the limit; ROGER acknowledges receipt without clearly stating inability or resolving the instruction. 145 is feasible in this dossier, not yet assigned. Neither the schedule nor this proposal establishes traffic compatibility; no emergency is described.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('123a1ad4-0000-4000-8000-0000123a1ad4', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Fermer la boucle', 3, 3, 'Après votre collationnement « descendons 4 500 ft », l’ATC répond « négatif, je répète, descendez [masqué] ». La fiche prévoyait 6 500 ft. Quelle conclusion et quelle demande sont justifiées par le message reçu ?', 'After your readback “descending 4,500 ft”, ATC replies “negative, I say again, descend [blocked]”. The briefing expected 6,500 ft. Which conclusion and request are supported by the received message?', '["6 500 ft confirmé par le briefing ; collationner cette valeur", "Descente annulée par « négatif » ; annoncer la fin de descente", "Écart confirmé, niveau corrigé inconnu ; demander sa répétition", "4 500 ft confirmé faute de remplacement ; annoncer la poursuite"]', '["6,500 ft confirmed by the briefing; read back that value", "Descent cancelled by “negative”; report stopping descent", "Discrepancy confirmed, corrected level unknown; request repetition", "4,500 ft confirmed without replacement; report continuing"]', 'Écart confirmé, niveau corrigé inconnu ; demander sa répétition', 'Le contrôleur corrige le collationnement et annonce une descente, mais le niveau est masqué. Le rejet invalide 4 500 comme valeur confirmée par cet échange ; le briefing ne fournit pas la correction ; « négatif » n’annule pas à lui seul toute descente alors que « descendez » est reçu. Demander le niveau manquant. Ce fragment ne permet ni de chiffrer le niveau corrigé ni de connaître la position verticale réelle.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'The controller corrects the readback and states descent, but the level is blocked. Rejection prevents treating 4,500 as confirmed by this exchange; the briefing does not supply the correction; “negative” alone does not cancel all descent when “descend” was received. Request the missing level. This fragment establishes neither the corrected level nor the aircraft’s actual vertical position.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('123a8f34-0000-4000-8000-0000123a8f34', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Distinguer les autorisations', 3, 3, 'Au point d''attente, autorisation « alignez-vous piste 32 et attendez ». Quelle limite doit rester dans la réponse ?', 'At the holding point, clearance “line up runway 32 and wait”. Which limit must remain in the reply?', '["Traverser 32 vers la voie opposée", "Attendre après alignement ; pas de décollage autorisé", "Maintenir avant la piste malgré l''alignement demandé", "Décoller après le précédent trafic sans autre instruction"]', '["Cross 32 to the opposite taxiway", "Wait after line-up; no take-off clearance", "Hold short despite the line-up instruction", "Take off after preceding traffic without further instruction"]', 'Attendre après alignement ; pas de décollage autorisé', 'Alignement, traversée et décollage sont des actions distinctes. « Attendez » limite l’autorisation à l’alignement suivi d’une attente : la traversée substitue une autre action, le maintien avant piste réduit à tort la portée comprise, et le passage du précédent trafic n’ajoute pas une autorisation de décoller. Cette lecture du message ne dispense pas de vérifier que l’action peut être exécutée en sécurité.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'Line-up, crossing and take-off are distinct actions. “Wait” limits clearance to lining up and waiting: crossing substitutes another action, holding short incorrectly narrows the understood scope, and preceding traffic passing does not add take-off clearance. Understanding the message does not remove the need to check that the action can be executed safely.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('123a8f35-0000-4000-8000-0000123a8f35', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Distinguer les autorisations', 3, 3, 'Clairance d''approche reçue ; plus tard « continuez l''approche ». Aucune autorisation d''atterrir. Quel état inscrire ?', 'Approach clearance received; later “continue approach”. No landing clearance. Which state applies?', '["Approche autorisée, atterrissage encore non autorisé", "Atterrissage autorisé par la deuxième transmission", "Approche annulée en l''absence de clairance d''atterrir", "Atterrissage autorisé si la piste est visuellement libre"]', '["Approach cleared, landing not yet cleared", "Landing cleared by the second transmission", "Approach cancelled without landing clearance", "Landing cleared if runway visually clear"]', 'Approche autorisée, atterrissage encore non autorisé', 'La clairance d’approche reste valable ; « continuez » n’accorde pas l’atterrissage distinct. Lui attribuer cette portée ajoute une autorisation absente ; annuler l’approche confond deux autorisations ; voir une piste libre ne remplace pas la clairance d’atterrir. La hauteur, la stabilisation et le trafic ne sont pas fournis : ce dossier ne tranche pas une décision réelle de poursuite ou de remise de gaz.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'Approach clearance remains valid; “continue” does not grant separate landing clearance. Giving it that scope adds missing authorisation; cancelling the approach confuses two clearances; seeing an empty runway does not replace landing clearance. Height, stabilisation and traffic are not provided: this dossier cannot settle an actual continue-or-go-around decision.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('1239a678-0000-4000-8000-00001239a678', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Collationner les éléments de sécurité', 3, 3, 'Clairance conditionnelle correctement émise à AER684 : derrière le bimoteur en courte finale, alignez-vous piste 24 derrière. Ce trafic est identifié sans ambiguïté par le pilote et le contrôleur et sera le premier à passer devant l’avion. Quel collationnement conserve action et condition ?', 'A conditional clearance is properly issued to AER684: behind the twin on short final, line up runway 24 behind. Pilot and controller unambiguously identify that traffic, which will be the first to pass in front of the aircraft. Which readback preserves action and condition?', '["Alignons piste 24, bimoteur en finale en vue, AER684", "Derrière le bimoteur en finale, traversons 24 derrière, AER684", "Derrière le bimoteur en finale, décollons 24 derrière, AER684", "Derrière le bimoteur en finale, alignons 24 derrière, AER684"]', '["Lining up runway 24, twin on final in sight, AER684", "Behind the twin on final, crossing 24 behind, AER684", "Behind the twin on final, taking off 24 behind, AER684", "Behind the twin on final, lining up 24 behind, AER684"]', 'Derrière le bimoteur en finale, alignons 24 derrière, AER684', 'La bonne réponse conserve le trafic conditionnant, l’alignement et « derrière ». Signaler le trafic en vue sans conserver la condition ne dit pas que l’alignement attendra son passage ; traversée et décollage substituent chacun une autre action. La condition porte sur le trafic précisément identifié : voir un autre avion ne la remplit pas. Ce collationnement n’autorise pas un départ après alignement.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', 'The correct reply retains the conditioning traffic, line-up and “behind”. Reporting traffic in sight without retaining the condition does not state that line-up will await its passage; crossing and take-off each substitute another action. The condition concerns the specifically identified traffic: seeing a different aircraft does not satisfy it. This readback does not clear departure after line-up.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('123a8f37-0000-4000-8000-0000123a8f37', '1db230b2-0000-4000-8000-00001db230b2', 'ATPL', 'communications', 'communications', 'Distinguer les autorisations', 3, 3, 'Lire le journal radio en annexe : messages pédagogiques abrégés, aucun autre amendement. À 10:45, quelle synthèse distingue les paramètres encore confirmés et la correction à obtenir pour AER736 ? Il s’agit de reconstruire l’instruction, pas de choisir une manœuvre à partir de la seule annexe.

![ATPL_090_001 — journal radio](/illustrations/atpl-090-001-radio-log.svg)', 'Read the attached radio log: abbreviated training messages, no other amendments. At 10:45, which summary distinguishes still-confirmed parameters from the correction required for AER736? Reconstruct the instruction; do not select a manoeuvre from the annex alone.

![ATPL_090_001 — radio log](/illustrations/en/atpl-090-001-radio-log.svg)', '["Nouveau cap inconnu / 7 500 ft / 175 kt ; redemander le cap", "Nouveau cap inconnu / 8 500 ft / 185 kt ; redemander le cap", "Nouveau cap inconnu / 7 500 ft / 185 kt ; redemander le cap", "Nouveau cap 095 / 7 500 ft / 185 kt ; confirmer le collationnement"]', '["New heading unknown / 7,500 ft / 175 kt; request heading again", "New heading unknown / 8,500 ft / 185 kt; request heading again", "New heading unknown / 7,500 ft / 185 kt; request heading again", "New heading 095 / 7,500 ft / 185 kt; confirm the readback"]', 'Nouveau cap inconnu / 7 500 ft / 185 kt ; redemander le cap', '10:42 remplace l’altitude initiale par 7 500 ft et donne cap 075. La vitesse 175 à 10:43 concerne AER763 : AER736 garde 185. À 10:44 le nouveau cap est masqué ; le collationnement 095 est rejeté à 10:45 et la correction reste masquée. Donc nouvelle valeur inconnue, à redemander, sans effacer les paramètres confirmés. 095 transforme une réponse rejetée en instruction ; 175 mélange les indicatifs ; 8 500 oublie la modification d’altitude. Le dernier cap entièrement reçu est 075, mais il ne fournit pas la valeur du nouvel amendement. L’annexe ne montre ni cap réel ni altitude atteinte.

![ATPL_090_001](/illustrations/atpl-090-001.svg)', '10:42 replaces the initial altitude with 7,500 ft and assigns heading 075. Speed 175 at 10:43 addresses AER763: AER736 retains 185. At 10:44 the new heading is blocked; readback 095 is rejected at 10:45 and the correction remains blocked. The new value is therefore unknown and must be requested without erasing confirmed parameters. 095 turns a rejected reply into an instruction; 175 mixes callsigns; 8,500 misses the altitude amendment. The last fully received heading is 075, but it does not supply the new amendment’s value. The annex shows neither actual heading nor achieved altitude.

![ATPL_090_001](/illustrations/en/atpl-090-001.svg)', '["ATPL", "exam-mcq", "exam-subject:090"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Point équitemps et point de retour', 'Equal-time point and safe return', '**Objectif :** L’élève peut calculer ETP et limite de retour, réviser un bilan temps/carburant après changement de vent et préciser les conditions encore inconnues.

## Définir les hypothèses

![ATPL_033_001](/illustrations/atpl-033-001.svg)

On étudie une route rectiligne A–B, avec vitesses sol constantes, tous moteurs en fonctionnement et sans temps de virage, montée ou descente. Le point équitemps (ETP) est celui où revenir à A et poursuivre vers B demandent le même temps. Il ne garantit ni carburant suffisant ni accessibilité météo des terrains. Noter D la distance A–B, H la vitesse sol vers A et O la vitesse sol vers B. Toutes les vitesses doivent correspondre au scénario étudié.

### Fixer le périmètre du bilan
Le point de retour est aussi nommé PSR (point of safe return) ou PNR selon le contexte. Ici il désigne la limite calculée pour revenir à A en protégeant les allocations exclues ; « safe » ne certifie pas la météo ni la faisabilité de l’approche. Pour une branche, temps en h = NM/kt et carburant en kg = temps × kg/h. Un vent strictement aligné transforme TAS en GS ; les débits restent ceux du profil fourni, même si les vitesses changent. Ne pas déduire le débit du seul vent. Les exercices excluent virage, montée et descente uniquement lorsqu’ils le disent.

## Calculer et contrôler le point équitemps

À la distance x de A : temps retour = x/H ; temps poursuite = (D−x)/O. Leur égalité donne x = D×H/(H+O). Exemple : D = 600 NM, H = 180 kt, O = 120 kt ; x = 360 NM de A. Contrôle : 360/180 = 2 h et 240/120 = 2 h. On mesure x depuis A, et non depuis B. L’ETP n’est au milieu que si H = O. Une hausse de H, les autres données constantes, éloigne l’ETP de A.

### Temps égaux ne signifie pas carburants égaux
À l’ETP, multiplier le temps commun par le débit propre à chaque direction. Si les débits diffèrent, les besoins diffèrent. Pour prévoir l’heure de passage à l’ETP depuis une position actuelle x0, utiliser (x−x0)/G futur, puis l’ajouter à l’heure actuelle. Le temps déjà volé ne s’ajoute pas aux temps restant vers A ou B. Après changement de vent, recalculer H et O pour les trajets futurs, sans recalculer rétroactivement le carburant effectivement consommé.

## Calculer le point de retour

Le point de retour dépend de l’autonomie utilisable pour l’aller-retour, après exclusion des réserves et autres allocations imposées au scénario. Avec débit constant identique dans les deux sens, notons E cette autonomie en heures et G la vitesse sol à l’aller. À une distance x : x/G + x/H = E, donc x = E×G×H/(G+H). Exemple fictif : E = 4 h, G = 120 kt, H = 180 kt ; x = 288 NM. Temps aller = 2,4 h, retour = 1,6 h. Ce modèle simplifié ne remplace pas un calcul opérationnel avec les consommations réelles.

### Débits différents : revenir au bilan par branche
Noter F l’allocation utilisable pour les deux branches, fG le débit aller et fH le débit retour. Le coût aller par NM est fG/G ; celui du retour est fH/H. À la limite : F = x fG/G + x fH/H, donc x = F/(fG/G + fH/H). Cette équation dérive de la somme des deux consommations ; elle évite d’inventer une autonomie unique avec la moyenne arithmétique des débits. Si les débits sont identiques, on retrouve le modèle précédent.

**Exemple guidé distinct, conditions constantes :** F=1120 kg ; G=160 kt, fG=240 kg/h ; H=200 kt, fH=260 kg/h. Coûts : 1,5 et 1,3 kg/NM. Limite x=1120/2,8=400 NM. Contrôle séparé : aller 2,5 h et 600 kg ; retour 2 h et 520 kg ; somme 1120 kg. Une moyenne non pondérée des débits serait fausse parce que les temps des branches diffèrent. Si les conditions varient par tronçon, additionner chaque temps et consommation au lieu d’appliquer un coût unique.

## Décider et actualiser

Dans l’exemple, le point de retour à 288 NM est atteint avant l’ETP à 360 NM. Les deux points répondent à des questions différentes. Des débits différents imposent de raisonner en carburant par branche ; une panne impose un nouveau scénario de vitesses, altitude et consommation. Réévaluer avec vent réel, carburant mesuré, météo, NOTAM et disponibilité des terrains. Pour 900 kg dédiés à l’aller-retour et un débit constant de 225 kg/h, E = 4 h. Les 900 kg sont une allocation d’exercice : ils n’incluent pas une réserve légale universelle.

### Révision en vol : repartir du restant mesuré
À x0 de A, soit Frest le carburant mesuré restant **moins** les allocations protégées. Si l’on poursuit y NM avant de revenir, la distance retour est x0+y. Le besoin futur vaut y fG/G + (x0+y) fH/H. La limite supplémentaire est donc y = (Frest − x0 fH/H)/(fG/G + fH/H). Un numérateur négatif indique que même le retour immédiat dépasse cette allocation ; un résultat positif n’autorise pas à ignorer météo, procédures ou autres contraintes.

**Exemple guidé de révision :** à x0=80 NM, 824 kg mesurés dont 160 kg protégés, donc Frest=664 kg. Vitesses/débits actualisés : G=160, fG=240 ; H=200, fH=260. Retour immédiat : 104 kg. Il reste 560 kg pour la poursuite et l’allongement du retour, soit y=560/2,8=200 NM ; position limite 280 NM de A. Contrôle : 300 kg pour les 200 NM futurs + 364 kg pour revenir de 280 NM =664 kg. Les 160 kg restent protégés. Ne pas soustraire encore la consommation déjà reflétée dans la mesure de 824 kg.

Comparer aussi les durées et heures limites fournies : une solution en carburant peut échouer en temps. Les masses protégées de ces exemples sont des hypothèses pédagogiques, pas des réserves réglementaires universelles. Une panne ou une route modifiée exige les nouveaux profils, les consommations et les terrains appropriés ; l’absence d’une donnée doit être signalée.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 033 comporte 42 questions en 120 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — recueil Aircrew / Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)

**Support de révision ATPL(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can calculate an ETP and return limit, revise time and fuel balances after a wind change, and identify conditions that remain unknown.

## Define the assumptions

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)

Consider a straight A–B route with constant groundspeeds, all engines operating and no turning, climb or descent time. The equal-time point (ETP) is where returning to A and continuing to B take the same time. It does not guarantee sufficient fuel or suitable weather at either airfield. Let D be A–B distance, H groundspeed towards A and O groundspeed towards B. All speeds must match the scenario.

### Set the balance boundary
The return point is also called PSR (point of safe return) or PNR depending on context. Here it is the calculated limit for returning to A while protecting excluded allocations; “safe” does not certify weather or approach feasibility. For a leg, time in h = NM/kt and fuel in kg = time × kg/h. Strictly aligned wind converts TAS to GS; fuel flows remain those supplied for the profile even when speeds change. Do not infer fuel flow from wind alone. Exercises exclude turns, climb and descent only when stated.

## Calculate and cross-check the ETP

At distance x from A: return time = x/H; continuation time = (D−x)/O. Equality gives x = D×H/(H+O). Example: D = 600 NM, H = 180 kt, O = 120 kt; x = 360 NM from A. Cross-check: 360/180 = 2 h and 240/120 = 2 h. Measure x from A, not B. ETP is halfway only if H = O. Increasing H with other inputs fixed moves the ETP farther from A.

### Equal times do not mean equal fuel
At the ETP, multiply the common time by the fuel flow for each direction. Different flows give different requirements. To predict ETP passage from current position x0, use (x−x0)/future G and add it to current time. Elapsed flight time is not added to remaining times towards A or B. After a wind change, recalculate H and O for future travel, without retrospectively recalculating fuel actually consumed.

## Calculate the safe-return point

The safe-return point depends on usable out-and-back endurance after excluding reserves and other scenario allocations. With equal constant fuel flow in both directions, let E be that endurance in hours and G outbound groundspeed. At distance x: x/G + x/H = E, so x = E×G×H/(G+H). Fictional example: E = 4 h, G = 120 kt, H = 180 kt; x = 288 NM. Outbound time = 2.4 h; return = 1.6 h. This simplified model does not replace operational calculations using actual consumption.

### Unequal flows: return to the leg balance
Let F be the fuel allocated to both legs, fG outbound flow and fH return flow. Outbound fuel per NM is fG/G; return fuel per NM is fH/H. At the limit: F = x fG/G + x fH/H, hence x = F/(fG/G + fH/H). This equation comes from adding both fuel burns; it avoids inventing a single endurance from an arithmetic mean of flows. Equal flows recover the previous model.

**Separate guided example, constant conditions:** F=1120 kg; G=160 kt, fG=240 kg/h; H=200 kt, fH=260 kg/h. Costs: 1.5 and 1.3 kg/NM. Limit x=1120/2.8=400 NM. Separate check: outbound 2.5 h and 600 kg; return 2 h and 520 kg; total 1120 kg. An unweighted mean of flows is wrong because leg times differ. If conditions vary by segment, add each time and burn rather than applying one cost throughout.

## Decide and update

In this example, the safe-return point at 288 NM is reached before the ETP at 360 NM. The points answer different questions. Different fuel flows require fuel calculations by leg; a failure requires a new speed, altitude and consumption scenario. Reassess using actual wind, measured fuel, weather, NOTAMs and airfield availability. With 900 kg allocated to out-and-back flight and constant flow of 225 kg/h, E = 4 h. The 900 kg is an exercise allocation, not a universal legal reserve.

### In-flight revision: start from measured remaining fuel
At x0 from A, let Frem be measured fuel remaining **minus** protected allocations. If continuing y NM before returning, return distance is x0+y. Future burn is y fG/G + (x0+y) fH/H. The additional-distance limit is therefore y = (Frem − x0 fH/H)/(fG/G + fH/H). A negative numerator means even immediate return exceeds this allocation; a positive result does not remove weather, procedure or other constraints.

**Guided revision example:** at x0=80 NM, measured fuel is 824 kg including 160 kg protected, so Frem=664 kg. Updated speeds/flows: G=160, fG=240; H=200, fH=260. Immediate return costs 104 kg. There is 560 kg for continuation and the extra return distance, giving y=560/2.8=200 NM; the limiting position is 280 NM from A. Check: 300 kg for the future 200 NM + 364 kg to return from 280 NM =664 kg. The 160 kg stays protected. Do not subtract again burn already reflected in the 824 kg measurement.

Also compare supplied durations and time limits: a fuel-feasible solution may fail on time. Protected masses in these examples are training assumptions, not universal regulatory reserves. A failure or changed route needs updated profiles, fuel flows and suitable airfields; missing data must be identified.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 033 has 42 questions in 120 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)

**ATPL(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 35, '["ATPL", "mcq-four-options"]', '["L’élève peut calculer ETP et limite de retour, réviser un bilan temps/carburant après changement de vent et préciser les conditions encore inconnues."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed13ba-0000-4000-8000-000029ed13ba', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer et contrôler le point équitemps', 3, 3, 'Annexe : après la révision du vent, calculer l’ETP depuis A. Vitesses futures constantes, sans virage, montée ni descente. Quelle position ?

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Annex: after the wind revision, calculate the ETP from A. Constant future speeds, no turn, climb or descent. Which position?

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["490 NM", "350 NM", "420 NM", "588 NM"]', '["490 NM", "350 NM", "420 NM", "588 NM"]', '490 NM', 'H=245, O=175 : x=840×245/(245+175)=490 NM. Contrôle : 490/245=2 h et (840−490)/175=2 h. 350 mesure depuis B ou inverse H/O ; 420 suppose des vitesses égales ; 588 double O au dénominateur au lieu de sommer H+O. Aucun bilan carburant n’est encore fait.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'H=245, O=175: x=840×245/(245+175)=490 NM. Check: 490/245=2 h and (840−490)/175=2 h. 350 measures from B or swaps H/O; 420 assumes equal speeds; 588 doubles O in the denominator instead of adding H+O. No fuel assessment has yet been made.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed13bb-0000-4000-8000-000029ed13bb', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer et contrôler le point équitemps', 3, 3, 'Annexe, au point P : quels temps restants vers A et B, en minutes à 0,1 près ? Conditions futures constantes, sans autres temps.

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Annex, at P: what remaining times to A and B, in minutes to 0.1? Constant future conditions, no other time allowances.

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["72,0 / 154,3", "111,4 / 276,0", "51,4 / 72,0", "51,4 / 216,0"]', '["72.0 / 154.3", "111.4 / 276.0", "51.4 / 72.0", "51.4 / 216.0"]', '51,4 / 216,0', 'Retour : 60×210/245=51,43 min ; poursuite : 60×(840−210)/175=216 min. 72/154,3 inverse les vitesses directionnelles ; 111,4/276 ajoute l’heure déjà volée ; 51,4/72 utilise AP au lieu de PB vers B. Il s’agit des temps futurs depuis P, pas depuis le départ.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Return: 60×210/245=51.43 min; continuation: 60×(840−210)/175=216 min. 72/154.3 swaps directional speeds; 111.4/276 adds the hour already flown; 51.4/72 uses AP instead of PB towards B. These are future times from P, not elapsed times from departure.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed13bc-0000-4000-8000-000029ed13bc', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer et contrôler le point équitemps', 3, 3, 'Annexe : au point d’égalité des temps futurs, quels carburants de trajet vers A et B, hors allocation protégée ?

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Annex: at the point of equal future times, what trip fuel is needed towards A and B, excluding the protected allocation?

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["574 / 574 kg", "252 / 1008 kg", "588 / 560 kg", "560 / 588 kg"]', '["574 / 574 kg", "252 / 1008 kg", "588 / 560 kg", "560 / 588 kg"]', '588 / 560 kg', 'L’ETP est à 490 NM : chaque trajet dure 2 h. Retour 2×294=588 kg ; poursuite 2×280=560 kg. 560/588 permute les débits ; 574/574 remplace les débits par leur moyenne ; 252/1008 calcule les trajets depuis P. L’égalité des temps n’implique pas celle des consommations.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'ETP is 490 NM from A: each trip takes 2 h. Return 2×294=588 kg; continuation 2×280=560 kg. 560/588 swaps flows; 574/574 substitutes their mean; 252/1008 calculates travel from P. Equal times do not imply equal burns.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed0ffc-0000-4000-8000-000029ed0ffc', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Définir les hypothèses', 3, 3, 'Quelle égalité définit l’ETP dans un scénario fixé ?', 'Which equality defines the ETP in a fixed scenario?', '["Temps déjà volé et temps jusqu’à destination", "Temps futurs vers les deux terrains", "Carburants futurs vers les deux terrains", "Distances restant vers les deux terrains"]', '["Elapsed time and time to destination", "Future times to the two airfields", "Future fuel burns to the two airfields", "Remaining distances to the two airfields"]', 'Temps futurs vers les deux terrains', 'Le critère porte sur les deux temps à partir du même point. Les carburants peuvent différer avec les débits ; les distances peuvent différer avec les vitesses sol ; le temps déjà volé n’entre pas dans cette égalité. La définition seule ne valide aucun terrain.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'The criterion compares two times from the same point. Burns may differ with flows; distances may differ with groundspeeds; elapsed time is not part of this equality. The definition alone does not validate either airfield.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed13be-0000-4000-8000-000029ed13be', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer et contrôler le point équitemps', 3, 3, 'Autre route de 910 NM, vitesses sol égales à 260 kt dans les deux sens. Quel ETP depuis le départ et quel temps futur vers chaque extrémité ?', 'Another route is 910 NM long, with equal groundspeeds of 260 kt both ways. What ETP from departure and future time to either end?', '["455 NM et 105 min", "455 NM et 210 min", "260 NM et 60 min", "650 NM et 150 min"]', '["455 NM and 105 min", "455 NM and 210 min", "260 NM and 60 min", "650 NM and 150 min"]', '455 NM et 105 min', 'Vitesses égales : 910/2=455 NM ; 60×455/260=105 min de chaque côté. 210 min est le temps de toute la route ; 260 NM choisit arbitrairement une heure ; 650 NM donne 150 min au retour mais seulement 60 min vers l’arrivée. Contrôler les deux temps, pas un seul.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Equal speeds: 910/2=455 NM; 60×455/260=105 min either way. 210 min is the full-route time; 260 NM arbitrarily selects one hour; 650 NM gives 150 min back but only 60 min onward. Check both times, not just one.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed13bf-0000-4000-8000-000029ed13bf', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer et contrôler le point équitemps', 3, 3, 'Sur A–B=840 NM, O reste 175 kt mais H diminue de 245 à 210 kt. Nouveau ETP depuis A, au NM près ?', 'On A–B=840 NM, O stays 175 kt but H falls from 245 to 210 kt. New ETP from A, to the nearest NM?', '["490 NM, position conservée", "535 NM, plus éloigné de A", "382 NM, mesure depuis A", "458 NM, plus proche de A"]', '["490 NM, position retained", "535 NM, farther from A", "382 NM, measured from A", "458 NM, closer to A"]', '458 NM, plus proche de A', 'x=840×210/(210+175)=458,18 NM. Un retour plus lent exige d’être plus près de A pour égaliser les temps. 490 conserve H ancien ; 535 garde 245 au numérateur avec le nouveau dénominateur ; 382 donne la distance depuis B. Vérification : 458,18/210≈381,82/175.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'x=840×210/(210+175)=458.18 NM. A slower return requires being nearer A for equal times. 490 retains old H; 535 keeps 245 in the numerator with the new denominator; 382 gives distance from B. Check: 458.18/210≈381.82/175.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed0fff-0000-4000-8000-000029ed0fff', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Définir les hypothèses', 3, 3, 'Un calcul donne des temps égaux vers A et B et un carburant suffisant dans les deux cas. Météo et disponibilité des approches ne sont pas dans le dossier. Quelle conclusion est justifiée ?', 'A calculation gives equal times to A and B and sufficient fuel both ways. Weather and approach availability are absent. Which conclusion is justified?', '["Le terrain au débit moindre devient automatiquement approprié", "La distance moindre suffit pour désigner le terrain utilisable", "Bilan temps/carburant établi ; accessibilité à vérifier", "Les deux terrains sont validés par l’égalité des temps"]', '["The lower-flow direction automatically gives a suitable field", "The shorter distance is enough to identify a usable airfield", "Time/fuel balance established; suitability needs checking", "Equal times validate both airfields"]', 'Bilan temps/carburant établi ; accessibilité à vérifier', 'Les calculs n’établissent que les critères fournis. L’ETP ne fournit pas de météo ; un débit faible réduit un besoin sans valider l’approche ; une distance moindre ne prouve ni ouverture ni accessibilité. Il manque des données pour choisir opérationnellement le terrain.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'The calculations establish only the supplied criteria. ETP supplies no weather; lower flow reduces a requirement without validating an approach; shorter distance proves neither availability nor suitability. Operational airfield selection needs more data.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed1782-0000-4000-8000-000029ed1782', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer le point de retour', 3, 3, 'Autre aller-retour depuis le départ : allocation 1485 kg, aller 198 kt/297 kg/h, retour 264 kt/330 kg/h. Conditions constantes, aucun autre temps ou carburant à ajouter. Limite de retour depuis le départ ?', 'Separate out-and-back flight from departure: allocation 1485 kg, outbound 198 kt/297 kg/h, return 264 kt/330 kg/h. Constant conditions, no other time or fuel allowances. Return limit from departure?', '["535,9 NM", "540 NM", "990 NM", "1188 NM"]', '["535.9 NM", "540 NM", "990 NM", "1188 NM"]', '540 NM', 'Coûts 297/198=1,5 et 330/264=1,25 kg/NM : x=1485/2,75=540 NM. Contrôle : 810 kg aller +675 kg retour=1485. 990 ignore le retour ; 1188 ignore l’aller ; 535,9 utilise la moyenne non pondérée 313,5 kg/h avec la formule d’autonomie. Les débits diffèrent et les temps aussi.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Costs 297/198=1.5 and 330/264=1.25 kg/NM: x=1485/2.75=540 NM. Check: 810 kg out +675 kg back=1485. 990 ignores return; 1188 ignores outbound travel; 535.9 uses the unweighted mean of 313.5 kg/h in the endurance formula. Both flows and times differ.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed1783-0000-4000-8000-000029ed1783', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer le point de retour', 3, 3, 'Annexe, au point P : après protection de l’allocation et financement du retour immédiat, quelle masse reste pour une poursuite et l’allongement correspondant du retour ?

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Annex, at P: after protecting the allocation and covering immediate return, what mass remains for further travel and its additional return distance?

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["588 kg", "840 kg", "1092 kg", "336 kg"]', '["588 kg", "840 kg", "1092 kg", "336 kg"]', '588 kg', 'Disponible pour les trajets : 1092−252=840 kg. Retour immédiat : (210/245)×294=252 kg. Solde 588 kg. 840 ne finance pas le retour immédiat ; 1092 omet les deux retraits ; 336 retire encore les 252 kg déjà consommés sur AP alors que la mesure les a déjà pris en compte.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Available for travel: 1092−252=840 kg. Immediate return: (210/245)×294=252 kg. Balance 588 kg. 840 does not cover immediate return; 1092 omits both deductions; 336 subtracts again the 252 kg already burned on AP although the measurement already reflects it.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('29ed1784-0000-4000-8000-000029ed1784', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer le point de retour', 3, 3, 'Annexe, à P : quelle distance supplémentaire maximale avant demi-tour respecte l’allocation protégée ? Conditions futures constantes, aucun autre poste.

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Annex, at P: what maximum additional distance before turning back preserves the protected allocation? Constant future conditions, no other allowances.

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["300 NM supplémentaires", "420 NM supplémentaires", "120 NM supplémentaires", "210 NM supplémentaires"]', '["300 NM additional", "420 NM additional", "120 NM additional", "210 NM additional"]', '210 NM supplémentaires', 'Futur : 1,6y+1,2(210+y)=840, donc 2,8y=588 et y=210 NM. La position limite est 420 NM de A. 300 omet le retour de la distance déjà parcourue ; 420 confond distance totale et supplémentaire ; 120 finance deux fois le retour immédiat (840−2×252)/2,8. Contrôle : 336+504=840 kg.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Future burn: 1.6y+1.2(210+y)=840, so 2.8y=588 and y=210 NM. Limiting position is 420 NM from A. 300 omits return over distance already flown; 420 confuses total and additional distance; 120 covers immediate return twice, (840−2×252)/2.8. Check: 336+504=840 kg.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('13b5d834-0000-4000-8000-000013b5d834', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Calculer le point de retour', 3, 3, 'Avec des débits constants mais différents et des temps aller/retour inégaux, quelle méthode donne le bilan exact du modèle ?', 'With constant but different flows and unequal outbound/return times, which method gives the exact model balance?', '["Multiplier le temps total par le débit le plus faible", "Multiplier le temps total par le débit le plus élevé", "Sommer chaque débit multiplié par son temps", "Multiplier le temps total par la moyenne simple des débits"]', '["Multiply total time by the lower flow", "Multiply total time by the higher flow", "Add each flow multiplied by its own time", "Multiply total time by the simple mean of flows"]', 'Sommer chaque débit multiplié par son temps', 'Le carburant est une somme de produits f×t. La moyenne simple exige ici des temps égaux ; le débit faible sous-estime la branche plus coûteuse ; le débit élevé peut majorer le besoin mais ne donne pas le bilan exact demandé. Une moyenne pondérée par les temps serait équivalente à la somme.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Fuel is a sum of f×t products. The simple mean would require equal times here; the lower flow underestimates the more costly leg; the higher flow may bound the requirement but is not the exact balance requested. A time-weighted mean would be equivalent to the sum.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('13b64c94-0000-4000-8000-000013b64c94', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Décider et actualiser', 3, 3, 'Annexe : poursuivre 100 NM depuis P puis revenir à A. Maximum de temps futur imposé pour l’exercice : 115 min. Quelle consommation et quelle durée, sans autre poste ?

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Annex: continue 100 NM from P then return to A. Exercise maximum future time: 115 min. What burn and duration, with no other allowances?

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["532 kg ; 140,6 min, temps dépassé", "532 kg ; 110,2 min, deux critères satisfaits", "280 kg ; 58,8 min, deux critères satisfaits", "784 kg ; 110,2 min, deux critères satisfaits"]', '["532 kg; 140.6 min, time exceeded", "532 kg; 110.2 min, both criteria met", "280 kg; 58.8 min, both criteria met", "784 kg; 110.2 min, both criteria met"]', '532 kg ; 110,2 min, deux critères satisfaits', 'Aller futur 100/175 h et 160 kg ; retour 310/245 h et 372 kg. Total 532 kg≤840 et 60×(100/175+310/245)=110,20 min≤115. 280/58,8 omet les 210 NM de retour déjà derrière P ; 784 compte la protection de 252 kg comme consommation ; 140,6 applique 175 kt au retour aussi. Les critères chiffrés passent, sans établir l’accessibilité de A.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Future outbound leg 100/175 h and 160 kg; return 310/245 h and 372 kg. Total 532 kg≤840 and 60×(100/175+310/245)=110.20 min≤115. 280/58.8 omits the 210 NM behind P on return; 784 counts the protected 252 kg as burn; 140.6 uses 175 kt on return too. Numerical criteria pass without establishing A’s suitability.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('13b64c95-0000-4000-8000-000013b64c95', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Décider et actualiser', 3, 3, 'Annexe : poursuivre depuis P jusqu’à l’ETP révisé puis revenir à A. À l’ETP, comparer carburant total prévu à bord et besoin retour incluant l’allocation protégée.

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Annex: continue from P to the revised ETP then return to A. At the ETP, compare expected total fuel aboard with return requirement including the protected allocation.

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["644 kg à bord ; 840 kg requis, manque 196 kg", "392 kg à bord ; 840 kg requis, manque 448 kg", "840 kg à bord ; 840 kg requis, équilibre", "644 kg à bord ; 588 kg requis, marge 56 kg"]', '["644 kg aboard; 840 kg required, short by 196 kg", "392 kg aboard; 840 kg required, short by 448 kg", "840 kg aboard; 840 kg required, balanced", "644 kg aboard; 588 kg required, margin 56 kg"]', '644 kg à bord ; 840 kg requis, manque 196 kg', 'ETP à 490, donc 280 NM futurs : (280/175)×280=448 kg ; à bord 1092−448=644 kg. Retour 588 +protection 252=840 kg : manque 196. 392 soustrait la protection d’un côté puis l’ajoute de l’autre ; 840 à bord soustrait la consommation passée AP au lieu du trajet futur ; 588 requis omet la protection. Ne pas confondre ETP et limite de retour.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'ETP at 490, hence 280 future NM: (280/175)×280=448 kg; aboard 1092−448=644 kg. Return 588 +protected 252=840 kg: short by 196. 392 subtracts the protection on one side then adds it on the other; 840 aboard subtracts past AP burn instead of future travel; 588 required omits protection. ETP and return limit are different.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('13b64c96-0000-4000-8000-000013b64c96', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Décider et actualiser', 3, 3, 'Variante au point P de l’annexe : seul H diminue à 210 kt, débit retour toujours 294 kg/h. Même carburant mesuré. Nouvelle distance supplémentaire maximale avant retour ?

![Dossier](/illustrations/atpl-033-001-revised-route.svg)', 'Variant at P in the annex: only H falls to 210 kt, return flow still 294 kg/h. Same measured fuel. New maximum additional distance before return?

![Dossier](/illustrations/en/atpl-033-001-revised-route.svg)', '["210 NM", "280 NM", "392 NM", "182 NM"]', '["210 NM", "280 NM", "392 NM", "182 NM"]', '182 NM', 'Retour coûte 294/210=1,4 kg/NM ; retour immédiat 294 kg. y=(840−294)/(1,6+1,4)=182 NM. Contrôle 182×1,6+(210+182)×1,4=291,2+548,8=840. 210 conserve l’ancien calcul ; 280 oublie le retour immédiat ; 392 est la position depuis A, pas la distance supplémentaire. Seuls les trajets futurs sont actualisés.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Return costs 294/210=1.4 kg/NM; immediate return is 294 kg. y=(840−294)/(1.6+1.4)=182 NM. Check 182×1.6+(210+182)×1.4=291.2+548.8=840. 210 retains the old calculation; 280 omits immediate return; 392 is position from A, not additional distance. Only future travel is updated.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('13b64c97-0000-4000-8000-000013b64c97', '139f637b-0000-4000-8000-0000139f637b', 'ATPL', 'flight_planning', 'flight_planning', 'Décider et actualiser', 3, 3, 'Après une panne, des vitesses sol révisées sont disponibles mais pas les débits du nouveau profil. Quel travail peut être établi sans inventer les données manquantes ? Comparaison rectiligne sans temps additionnel dans le modèle.', 'After a failure, revised groundspeeds are available but flows for the new profile are not. What can be established without inventing missing data? Straight-route comparison with no additional time in the model.', '["Nouvelle limite carburant en utilisant le débit moyen précédent", "Équivalence entre nouvel ETP et limite de retour", "ETP temporel du profil ; retour carburant encore à recalculer", "Ancienne limite de retour, puisque la distance totale reste fixe"]', '["New fuel limit using the previous mean flow", "Equivalence of new ETP and return limit", "Time-based ETP for the profile; fuel return limit still pending", "Old return limit, because total distance is unchanged"]', 'ETP temporel du profil ; retour carburant encore à recalculer', 'Avec distances et vitesses cohérentes, on peut comparer les temps. La limite carburant exige les nouveaux débits et allocations : ni distance inchangée ni moyenne ancienne ne les établissent. Assimiler ETP et retour confond temps et carburant. Les actions et terrains appropriés relèvent en plus des procédures et conditions réelles.

![ATPL_033_001](/illustrations/atpl-033-001.svg)', 'Consistent distances and speeds allow time comparison. The fuel limit needs updated flows and allocations: unchanged distance and an old mean do not supply them. Equating ETP with the return limit confuses time and fuel. Appropriate actions and airfields additionally depend on actual procedures and conditions.

![ATPL_033_001](/illustrations/en/atpl-033-001.svg)', '["ATPL", "exam-mcq", "exam-subject:033"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Vitesses air, Mach et données aérodynamiques', 'Airspeeds, Mach and air data', '**Objectif :** L’élève peut justifier et appliquer la chaîne IAS/CAS/EAS/TAS, combiner densité et température pour obtenir Mach, puis vérifier les limites et l’indépendance des sources sans confondre vitesse air et sol.

## Séparer les vitesses

![ATPL_022_001](/illustrations/atpl-022-001.svg)

IAS est la vitesse indiquée. CAS corrige les erreurs instrumentales et de position ; EAS corrige ensuite les effets de compressibilité ; TAS est la vitesse réelle par rapport à la masse d’air. Le vent transforme le vecteur vitesse air en vecteur vitesse sol. Dans les exercices à faible Mach, on peut assimiler CAS et EAS seulement lorsque l’énoncé le permet. Une valeur de vitesse n’a de sens qu’avec son type et son unité.

### Appliquer chaque correction à la bonne grandeur
Une table de calibration fournit le signe de la correction IAS→CAS ; ne pas le choisir de mémoire. La correction CAS→EAS dépend de la compressibilité et des conditions : ce n’est pas une correction de vent. Les corrections locales fournies dans les exercices sont des données pédagogiques arrondies, valables uniquement au point ou dans l’intervalle indiqué, sans extrapolation à un avion réel.

**Exemple guidé :** IAS 178 kt ; correction instrument/position +5 kt ; correction de compressibilité −1 kt ; σ = 0,7225. CAS = 183, EAS = 182, puis TAS = 182/0,85 = 214,12 kt. Contrôle inverse : 214,12 × 0,85 ≈ 182 ; ajouter 1 redonne CAS 183, puis retrancher 5 redonne IAS 178. Appliquer la densité directement à l’IAS sauterait deux étapes. Une correction négative fournie n’autorise pas à soustraire aussi un vent avant de calculer TAS.

## Densité et vitesse vraie

Avec σ = densité locale / densité standard au niveau de la mer, TAS = EAS/√σ. Exemple : EAS 200 kt et σ = 0,64 donnent TAS = 250 kt. À EAS constante, une densité plus faible correspond à une TAS plus élevée. Ne pas utiliser cette relation pour déduire directement la vitesse sol sans vent. Les calculs supposent des données corrigées et un écoulement approprié au modèle.

### Pourquoi la racine carrée ?
La pression dynamique vaut q = ½ρTAS² ; l’EAS est définie par q = ½ρ0EAS². L’égalité donne EAS = TAS√σ. Cette définition ne suppose pas CAS = EAS : corriger la compressibilité en amont lorsque nécessaire. À EAS constante, TAS2/TAS1 = √(σ1/σ2). À TAS constante, une densité moindre réduit l’EAS.

Sur une branche rectiligne avec vent strictement aligné, sans changement de conditions, GS = TAS − vent de face ou TAS + vent arrière, puis temps = distance/GS. En présence de travers, un triangle des vitesses est nécessaire ; ne pas soustraire toute la vitesse du vent. Une vitesse GPS est une vitesse sol, pas une mesure indépendante de pression dynamique.

## Mach et température

Mach = TAS / vitesse locale du son. La vitesse du son dans l’air dépend de la température absolue : a ∝ √T. Pour l’exercice, si a = 600 kt et TAS = 450 kt, Mach = 0,75. À Mach constant, une baisse de T réduit la TAS. Utiliser des kelvins : 15 °C ≈ 288 K, −45 °C ≈ 228 K. La température totale mesurée en vol rapide inclut un réchauffement dynamique ; elle n’est pas directement la température statique de l’air.

### Combiner température, Mach et réchauffement
Pour le modèle d’air parfait à γ constant fourni, a = √(γRT). En nœuds, les exercices peuvent fournir a ≈ 38,967√T avec T en K. Convertir T = °C + 273,15 avant la racine ; le coefficient intègre les unités. Si une vitesse du son de référence est fournie, a2 = a1√(T2/T1), puis TAS = Ma. À Mach constant, TAS suit √T ; à TAS constante, Mach varie comme 1/√T.

Pour une sonde idéale de récupération totale, sans chauffage parasite, Tt/T = 1 + 0,2M² lorsque γ = 1,4. Exemple distinct : T = 260 K et M = 0,5 donnent Tt = 273 K ; retrouver T = 273/1,05 = 260 K. Cette relation suppose une mesure totale idéale ; une sonde réelle nécessite son facteur de récupération et ses corrections. Employer Tt comme T surestime a et sous-estime Mach à TAS fixée. Une hausse de Tt peut provenir d’une hausse de Mach sans réchauffement de l’atmosphère.

## Détecter les incohérences

Les données aérodynamiques dépendent des pressions totale et statique et des capteurs associés. Une obstruction peut affecter plusieurs instruments ; plusieurs affichages partageant la même source ne constituent pas des vérifications indépendantes. Comparer les sources réellement indépendantes et appliquer les procédures de vitesse non fiable propres à l’avion. VMO et MMO sont des limites distinctes : respecter celle qui devient contraignante, sans supposer qu’une IAS acceptable garantit un Mach acceptable.

### Ramener les plafonds à une même référence
Vérifier séparément IAS≤VMO et M≤MMO selon les conventions du dossier. Pour comparer leurs effets, convertir le plafond Mach en TAS = MMO×a, puis EAS = TAS√σ, puis remonter les corrections locales vers CAS et IAS. Prendre le plafond IAS le plus restrictif ; ne pas comparer directement un nombre de Mach à des nœuds. La validité des corrections sur l’intervalle recherché doit être donnée.

Un capteur commun peut alimenter plusieurs afficheurs et faire apparaître un accord trompeur. Tracer les sources totale/statique, pas seulement compter les écrans. Une source indépendante en désaccord mérite comparaison, mais n’est pas automatiquement déclarée juste. Les procédures de vitesse non fiable fixent les actions ; une moyenne ou une substitution par GS ne restaure pas une IAS fiable.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 022 comporte 60 questions en 90 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA PHAK — instruments](https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments)
- [NASA Glenn — vitesse du son](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/speed-of-sound-interactive/)
- [NASA Glenn — relations isentropiques](https://www.grc.nasa.gov/www/k-12/airplane/isentrop.html)
- [FAA — définitions des vitesses air](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/prh_change1_changes.pdf)

**Support de révision ATPL(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can justify and apply the IAS/CAS/EAS/TAS chain, combine density and temperature to obtain Mach, then check limits and source independence without confusing airspeed and groundspeed.

## Separate the airspeeds

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)

IAS is indicated airspeed. CAS corrects instrument and position errors; EAS then corrects compressibility effects; TAS is true speed relative to the air mass. Wind converts the air-velocity vector into the ground-velocity vector. In low-Mach exercises, CAS and EAS may be treated alike only when allowed by the problem. A speed value requires both its type and unit.

### Apply each correction to the right quantity
A calibration table supplies the sign of the IAS→CAS correction; do not guess it from memory. The CAS→EAS correction depends on compressibility and conditions, not wind. Local corrections supplied in exercises are rounded training data, valid only at the stated point or within the stated interval, with no extrapolation to a real aircraft.

**Guided example:** IAS 178 kt; instrument/position correction +5 kt; compressibility correction −1 kt; σ = 0.7225. CAS = 183, EAS = 182, then TAS = 182/0.85 = 214.12 kt. Inverse check: 214.12 × 0.85 ≈ 182; add 1 to recover CAS 183, then subtract 5 to recover IAS 178. Applying density directly to IAS skips two steps. A supplied negative correction does not justify also subtracting wind before computing TAS.

## Density and true airspeed

With σ = local density / standard sea-level density, TAS = EAS/√σ. Example: EAS 200 kt and σ = 0.64 give TAS = 250 kt. At constant EAS, lower density corresponds to higher TAS. This does not directly determine groundspeed without wind information. Calculations assume corrected inputs and flow appropriate to the model.

### Why the square root?
Dynamic pressure is q = ½ρTAS²; EAS is defined by q = ½ρ0EAS². Equating them gives EAS = TAS√σ. This definition does not assume CAS = EAS: apply compressibility correction first when needed. At constant EAS, TAS2/TAS1 = √(σ1/σ2). At constant TAS, lower density reduces EAS.

On a straight leg with strictly aligned wind and unchanged conditions, GS = TAS − headwind or TAS + tailwind, then time = distance/GS. Crosswind requires a velocity triangle; do not subtract the whole wind speed. GPS measures groundspeed, not independent dynamic pressure.

## Mach and temperature

Mach = TAS / local speed of sound. Sound speed in air depends on absolute temperature: a ∝ √T. In the exercise, a = 600 kt and TAS = 450 kt give Mach = 0.75. At constant Mach, lower T reduces TAS. Use kelvins: 15 °C ≈ 288 K, −45 °C ≈ 228 K. Total temperature measured in fast flight includes ram heating; it is not directly static air temperature.

### Combine temperature, Mach and ram rise
For the supplied constant-γ perfect-air model, a = √(γRT). Exercises may supply a ≈ 38.967√T in knots with T in K. Convert T = °C + 273.15 before taking the root; the coefficient includes units. With a reference sound speed, a2 = a1√(T2/T1), then TAS = Ma. At constant Mach, TAS follows √T; at constant TAS, Mach varies as 1/√T.

For an ideal full-recovery probe without parasitic heating, Tt/T = 1 + 0.2M² when γ = 1.4. Separate example: T = 260 K and M = 0.5 give Tt = 273 K; recover T = 273/1.05 = 260 K. This assumes ideal total-temperature measurement; a real probe needs its recovery factor and corrections. Using Tt as T overestimates a and underestimates Mach at fixed TAS. Tt may rise because Mach increases without atmospheric warming.

## Detect inconsistencies

Air data depend on total and static pressure and associated sensors. A blockage can affect several instruments; displays sharing one source are not independent cross-checks. Compare genuinely independent sources and follow aircraft-specific unreliable-airspeed procedures. VMO and MMO are separate limits: respect whichever is limiting, without assuming acceptable IAS guarantees acceptable Mach.

### Express limits on a common reference
Check IAS≤VMO and M≤MMO separately under the dossier conventions. To compare their effects, convert the Mach ceiling to TAS = MMO×a, then EAS = TAS√σ, then reverse local corrections through CAS to IAS. Use the more restrictive IAS ceiling; do not compare a Mach number directly with knots. Correction validity across the required interval must be supplied.

A shared sensor may feed several displays and create misleading agreement. Trace total/static sources rather than counting screens. A disagreeing independent source deserves comparison but is not automatically correct. Unreliable-airspeed procedures specify actions; averaging or substituting GS does not restore reliable IAS.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 022 has 60 questions in 90 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-8-flight-instruments)
- [Reference 4](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/speed-of-sound-interactive/)
- [Reference 5](https://www.grc.nasa.gov/www/k-12/airplane/isentrop.html)
- [Reference 6](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/prh_change1_changes.pdf)

**ATPL(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 35, '["ATPL", "mcq-four-options"]', '["L’élève peut justifier et appliquer la chaîne IAS/CAS/EAS/TAS, combiner densité et température pour obtenir Mach, puis vérifier les limites et l’indépendance des sources sans confondre vitesse air et sol."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24dfba-0000-4000-8000-00000d24dfba', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Densité et vitesse vraie', 3, 3, 'Dans l’annexe, appliquer les corrections signées puis la densité. Quel triplet CAS/EAS/TAS obtient-on, à 0,1 kt près ?

![Dossier](/illustrations/atpl-022-001-air-data.svg)', 'Using the annex, apply signed corrections then density. Which CAS/EAS/TAS triplet results, to 0.1 kt?

![Dossier](/illustrations/en/atpl-022-001-air-data.svg)', '["259,5 / 252,0 / 360,0 kt", "247,5 / 240,0 / 342,9 kt", "259,5 / 259,5 / 370,7 kt", "259,5 / 252,0 / 514,3 kt"]', '["259.5 / 252.0 / 360.0 kt", "247.5 / 240.0 / 342.9 kt", "259.5 / 259.5 / 370.7 kt", "259.5 / 252.0 / 514.3 kt"]', '259,5 / 252,0 / 360,0 kt', 'CAS = 253,5 + 6 = 259,5 ; EAS = 259,5 − 7,5 = 252 ; TAS = 252/√0,49 = 360. 247,5 inverse la correction instrumentale ; 259,5 utilisé comme EAS omet la compressibilité ; 514,3 divise par σ sans racine. Ce triplet ne contient pas la vitesse sol.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'CAS = 253.5 + 6 = 259.5; EAS = 259.5 − 7.5 = 252; TAS = 252/√0.49 = 360. 247.5 reverses instrument correction; using 259.5 as EAS omits compressibility; 514.3 divides by σ without a root. This triplet does not contain groundspeed.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24dbfa-0000-4000-8000-00000d24dbfa', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Séparer les vitesses', 3, 3, 'Quelle association correction/grandeur obtenue respecte la chaîne de vitesses ?', 'Which correction/result association respects the airspeed chain?', '["Densité appliquée à la CAS sans autre condition → EAS", "Vent appliqué à l’IAS → TAS", "Compressibilité appliquée à la TAS → GS", "Erreurs instrumentales et de position de l’IAS → CAS"]', '["Density applied to CAS without further conditions → EAS", "Wind applied to IAS → TAS", "Compressibility applied to TAS → GS", "IAS instrument and position errors → CAS"]', 'Erreurs instrumentales et de position de l’IAS → CAS', 'CAS corrige la mesure instrumentale et l’installation. EAS corrige ensuite la compressibilité, pas la densité ; le vent relie TAS et GS, pas IAS et TAS ; GS ne résulte pas d’une correction de compressibilité. Une hypothèse CAS≈EAS doit être explicitement justifiée.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'CAS corrects instrument and installation effects. EAS then corrects compressibility rather than density; wind connects TAS and GS, not IAS and TAS; compressibility correction does not produce GS. Any CAS≈EAS assumption needs explicit justification.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24dbfb-0000-4000-8000-00000d24dbfb', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Séparer les vitesses', 3, 3, 'Un calculateur reçoit CAS et σ, mais aucune correction de compressibilité. Le dossier ne permet pas CAS≈EAS. Que manque-t-il pour appliquer TAS=EAS/√σ ?', 'A calculator receives CAS and σ but no compressibility correction. The dossier does not permit CAS≈EAS. What is missing before applying TAS=EAS/√σ?', '["Une nouvelle correction instrumentale déjà appliquée", "La GS pour remplacer directement EAS", "La relation CAS→EAS aux conditions considérées", "La composante de vent à retrancher de CAS"]', '["Another instrument correction already applied", "GS to substitute directly for EAS", "The CAS→EAS relation at the relevant conditions", "A wind component to subtract from CAS"]', 'La relation CAS→EAS aux conditions considérées', 'Il manque l’étape qui fournit EAS. Le vent intervient ensuite pour GS ; réappliquer la correction instrumentale compte deux fois la même étape ; GS utilise une autre référence. Sans données supplémentaires, aucune TAS unique n’est établie par la formule proposée.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'The step supplying EAS is missing. Wind later affects GS; repeating instrument correction counts the same step twice; GS uses another reference. Without additional data, the proposed formula does not establish a unique TAS.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24dbfc-0000-4000-8000-00000d24dbfc', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Séparer les vitesses', 3, 3, 'Un avion conserve sa TAS et traverse deux masses d’air de vents différents. Quelle conclusion distingue mesure air et déplacement sol ?', 'An aircraft keeps constant TAS and crosses two air masses with different winds. Which conclusion separates air-relative measurement and ground motion?', '["Le vent modifie la vitesse locale du son à température identique", "GS et route sol peuvent changer sans variation de TAS", "Une GS plus élevée impose une IAS plus élevée", "Une GS constante prouve une TAS constante"]', '["Wind changes local sound speed at unchanged temperature", "GS and ground track may change without changing TAS", "Higher GS requires higher IAS", "Constant GS proves constant TAS"]', 'GS et route sol peuvent changer sans variation de TAS', 'Le vecteur sol est la somme du vecteur air et du vent. Les deux conclusions IAS/TAS à partir de GS omettent ce second vecteur ; le son dépend ici de la température statique, pas du vent par rapport au sol. Sans densité, la valeur d’IAS n’est pas déduite de TAS seule.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'Ground velocity is the sum of air velocity and wind. Inferring IAS or TAS from GS omits that second vector; sound speed here depends on static temperature, not wind relative to the ground. Without density, IAS is not obtained from TAS alone.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24dfbe-0000-4000-8000-00000d24dfbe', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Densité et vitesse vraie', 3, 3, 'EAS maintenue à 238 kt ; σ passe de 0,49 à 0,36 ; vitesse du son inchangée à 620 kt. Quelle paire TAS/Mach finale, arrondie ?', 'EAS held at 238 kt; σ changes from 0.49 to 0.36; sound speed stays 620 kt. Which rounded final TAS/Mach pair?', '["396,7 kt / 0,640", "340,0 kt / 0,548", "142,8 kt / 0,230", "661,1 kt / 1,066"]', '["396.7 kt / 0.640", "340.0 kt / 0.548", "142.8 kt / 0.230", "661.1 kt / 1.066"]', '396,7 kt / 0,640', 'TAS = 238/0,6 = 396,67 ; M = 396,67/620 = 0,6398. 340/0,548 conserve l’ancien σ ; 142,8 multiplie par √σ ; 661,1 divise par σ. Contrôle : 396,67×0,6≈238. EAS constante ne signifie pas Mach constant quand la densité change.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'TAS = 238/0.6 = 396.67; M = 396.67/620 = 0.6398. 340/0.548 retains old σ; 142.8 multiplies by √σ; 661.1 divides by σ. Check: 396.67×0.6≈238. Constant EAS does not mean constant Mach when density changes.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24dfbf-0000-4000-8000-00000d24dfbf', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Densité et vitesse vraie', 3, 3, 'Branche rectiligne : IAS 266 kt, corrections +3 puis −5 kt, σ=0,5625, vent strictement de face 22 kt. Conditions constantes sur 198 NM, sans autre temps ajouté. Durée ?', 'Straight leg: IAS 266 kt, corrections +3 then −5 kt, σ=0.5625, strictly aligned headwind 22 kt. Constant conditions over 198 NM, no additional time. Duration?', '["33,8 min", "49,1 min", "31,8 min", "36,0 min"]', '["33.8 min", "49.1 min", "31.8 min", "36.0 min"]', '36,0 min', 'CAS 269, EAS 264, TAS 264/0,75=352 ; GS 352−22=330 ; temps = 60×198/330=36 min. 33,8 utilise TAS comme GS ; 49,1 retranche le vent à EAS (242 kt) ; 31,8 ajoute le vent (374 kt). Le modèle aligné est autorisé par l’énoncé ; il ne s’étend pas à un vent de travers.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'CAS 269, EAS 264, TAS 264/0.75=352; GS 352−22=330; time = 60×198/330=36 min. 33.8 uses TAS as GS; 49.1 subtracts wind from EAS (242 kt); 31.8 adds wind (374 kt). The stem permits the aligned-wind model; it does not extend to crosswind.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24e381-0000-4000-8000-00000d24e381', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Mach et température', 3, 3, 'Annexe : reconstruire TAS puis Mach et comparer VMO/MMO. Quelle conclusion porte sur ces deux seules limites fictives ?

![Dossier](/illustrations/atpl-022-001-air-data.svg)', 'Annex: reconstruct TAS then Mach and compare VMO/MMO. Which conclusion addresses these two fictional limits only?

![Dossier](/illustrations/en/atpl-022-001-air-data.svg)', '["Mach 0,625 ; VMO dépassée par TAS 360", "Mach 0,893 ; dépassement obtenu en divisant par σ", "Mach 0,625 ; IAS admise, MMO dépassé", "Mach 0,438 ; IAS et Mach admis"]', '["Mach 0.625; VMO exceeded by TAS 360", "Mach 0.893; exceedance obtained by dividing by σ", "Mach 0.625; IAS acceptable, MMO exceeded", "Mach 0.438; IAS and Mach acceptable"]', 'Mach 0,625 ; IAS admise, MMO dépassé', 'EAS 252/√0,49=360 ; M = 360/576=0,625 >0,62, tandis qu’IAS 253,5<265. 0,438 utilise EAS dans Mach ; comparer TAS 360 à VMO 265 mélange les types de vitesse ; 0,893 divise EAS par σ sans racine. Dépassement MMO réel dans le modèle, sans conclure sur toutes les autres limites.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'EAS 252/√0.49=360; M = 360/576=0.625>0.62, while IAS 253.5<265. 0.438 uses EAS in Mach; comparing TAS 360 with VMO 265 mixes speed types; 0.893 results from dividing EAS by σ without a root. MMO is exceeded in the model, without assessing all other limits.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24e382-0000-4000-8000-00000d24e382', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Mach et température', 3, 3, 'Mach maintenu à 0,72. La température statique passe de 256 à 225 K ; a initiale=624 kt. Même modèle d’air parfait. Quelle TAS finale ?', 'Mach held at 0.72. Static temperature changes from 256 to 225 K; initial a=624 kt. Same perfect-air model. What final TAS?', '["479,2 kt", "421,2 kt", "449,3 kt", "394,9 kt"]', '["479.2 kt", "421.2 kt", "449.3 kt", "394.9 kt"]', '421,2 kt', 'a finale=624√(225/256)=624×15/16=585 ; TAS=0,72×585=421,2. 449,3 conserve a initiale ; 394,9 applique le rapport T sans racine ; 479,2 inverse le rapport. Le vent n’est pas fourni : cette TAS ne donne pas la durée d’une branche.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'Final a=624√(225/256)=624×15/16=585; TAS=0.72×585=421.2. 449.3 retains initial a; 394.9 uses the T ratio without a root; 479.2 reverses the ratio. No wind is supplied, so this TAS does not establish leg time.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24e383-0000-4000-8000-00000d24e383', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Mach et température', 3, 3, 'Cette fois la TAS reste constante, et la température statique diminue. Même composition de l’air. Quel mécanisme gouverne Mach ?', 'This time TAS stays constant and static temperature falls. Same air composition. Which mechanism governs Mach?', '["a diminue, donc Mach augmente", "a augmente, donc Mach diminue", "a diminue, mais Mach reste fixe car TAS est fixe", "Mach suit directement la densité sans utiliser a"]', '["a decreases, so Mach increases", "a increases, so Mach decreases", "a decreases, but Mach stays fixed because TAS is fixed", "Mach follows density directly without using a"]', 'a diminue, donc Mach augmente', 'a∝√T diminue ; M=TAS/a augmente à numérateur fixe. La première erreur inverse la relation thermique ; la deuxième oublie le dénominateur ; la troisième remplace la définition de Mach par une relation de densité. La variation exacte exige le rapport des températures.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'a∝√T decreases; M=TAS/a rises with a fixed numerator. The first error reverses the temperature relationship; the second ignores the denominator; the third replaces the Mach definition with a density relation. Exact change needs the temperature ratio.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0d24e384-0000-4000-8000-00000d24e384', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Mach et température', 3, 3, 'SAT −37 °C, Mach 0,66. Utiliser T=°C+273,15 et a=38,967√T en kt. Quelle TAS à 1 kt près ?', 'SAT −37 °C, Mach 0.66. Use T=°C+273.15 and a=38.967√T in kt. TAS to the nearest knot?', '["156 kt", "453 kt", "599 kt", "395 kt"]', '["156 kt", "453 kt", "599 kt", "395 kt"]', '395 kt', 'T=236,15 K ; a≈598,81 kt ; TAS=0,66×598,81≈395,22 kt. 156 prend |−37| comme température absolue ; 453 ajoute 37 au lieu de le retrancher ; 599 s’arrête à la vitesse du son. Le coefficient fourni fixe le modèle et les unités ; aucun vent n’entre dans ce calcul.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'T=236.15 K; a≈598.81 kt; TAS=0.66×598.81≈395.22 kt. 156 uses |−37| as absolute temperature; 453 adds 37 instead of subtracting it; 599 stops at sound speed. The supplied coefficient fixes model and units; wind does not enter this calculation.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('17778c34-0000-4000-8000-000017778c34', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Mach et température', 3, 3, 'Sonde idéale, récupération totale, γ=1,4 : Tt=282 K et Mach indépendant 0,80. Utiliser Tt/T=1+0,2M². Quelle SAT et quel biais si Tt remplace SAT dans a à TAS fixée ?', 'Ideal full-recovery probe, γ=1.4: Tt=282 K and independently known Mach 0.80. Use Tt/T=1+0.2M². What SAT and bias if Tt replaces SAT in a at fixed TAS?', '["318,1 K ; Mach calculé trop faible", "282 K ; Mach calculé inchangé", "250 K ; Mach calculé trop faible", "250 K ; Mach calculé trop élevé"]', '["318.1 K; calculated Mach too low", "282 K; calculated Mach unchanged", "250 K; calculated Mach too low", "250 K; calculated Mach too high"]', '250 K ; Mach calculé trop faible', 'Facteur=1+0,2×0,80²=1,128 ; SAT = 282/1,128=250 K. Utiliser 282 augmente a, donc diminue M à TAS fixée. Le choix « 250 K ; Mach calculé trop élevé » inverse ce biais ; 318,1 multiplie au lieu de diviser ; 282 omet le réchauffement. Une sonde réelle demande ses corrections de récupération.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'Factor=1+0.2×0.80²=1.128; SAT = 282/1.128=250 K. Using 282 increases a, lowering M at fixed TAS. The “250 K; calculated Mach too high” choice reverses that bias; 318.1 multiplies rather than divides; 282 omits ram rise. A real probe requires recovery corrections.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('17778c35-0000-4000-8000-000017778c35', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Mach et température', 3, 3, 'À SAT constante, une sonde idéale indique une Tt plus élevée après accélération. Quelle vérification évite une conclusion thermique erronée ?', 'At constant SAT, an ideal probe shows higher Tt after acceleration. Which check avoids an incorrect thermal conclusion?', '["Corriger Tt uniquement avec la vitesse sol", "Relier l’augmentation de Tt au terme en Mach²", "Attribuer toute hausse de Tt à l’air extérieur plus chaud", "Remplacer SAT par Tt puisque la sonde fonctionne"]', '["Correct Tt using groundspeed alone", "Relate the Tt increase to the Mach-squared term", "Attribute every Tt rise to warmer outside air", "Replace SAT with Tt because the probe works"]', 'Relier l’augmentation de Tt au terme en Mach²', 'Tt=T(1+0,2M²) dans le modèle : une hausse de Mach suffit à augmenter Tt. Air extérieur plus chaud contredit SAT constante ; une sonde correcte peut mesurer Tt sans mesurer directement SAT ; GS contient le vent et ne remplace pas Mach. Le facteur de récupération serait à connaître hors modèle idéal.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'Tt=T(1+0.2M²) in this model: higher Mach alone raises Tt. Warmer outside air contradicts constant SAT; a working probe can measure Tt without directly measuring SAT; GS contains wind and cannot replace Mach. Recovery factor would be needed outside the ideal model.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('17780095-0000-4000-8000-000017780095', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Détecter les incohérences', 3, 3, 'Afficheurs A/B alimentés par Pt1 et Ps1 ; C par Pt2 et Ps2. A/B concordent, C diffère. Quel raisonnement respecte l’indépendance des mesures ?', 'Displays A/B use Pt1 and Ps1; C uses Pt2 and Ps2. A/B agree, C differs. Which reasoning respects measurement independence?', '["Comparer les deux chaînes ; A/B peuvent partager une erreur", "Voter deux contre un pour déclarer C défaillant", "Moyenner les trois affichages pour supprimer les erreurs", "Déclarer C juste du seul fait qu’il est indépendant"]', '["Compare the two chains; A/B may share an error", "Vote two against one to declare C faulty", "Average all three displays to remove errors", "Declare C correct solely because it is independent"]', 'Comparer les deux chaînes ; A/B peuvent partager une erreur', 'A/B apportent deux présentations d’une même chaîne, pas deux sources indépendantes. Le vote compte deux fois une source ; la moyenne peut conserver le biais ; l’indépendance de C ne prouve pas son exactitude. Identifier les sources et appliquer la procédure sans conclure quel capteur est fautif sur ce seul dossier.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'A/B present one chain twice, not two independent sources. Voting double-counts a source; averaging can retain bias; C being independent does not prove it accurate. Identify sources and follow the procedure without declaring a faulty sensor from this dossier alone.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('17780096-0000-4000-8000-000017780096', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Détecter les incohérences', 3, 3, 'Modèle local entre IAS 270 et 290 kt : CAS=IAS+4 ; EAS=CAS−10 ; σ=0,4225 ; a=590 kt. Limites fictives VMO 285 kt IAS et MMO 0,72. Quel plafond IAS respecte les deux, à 0,1 kt près sans arrondir vers le haut ?', 'Local model between IAS 270 and 290 kt: CAS=IAS+4; EAS=CAS−10; σ=0.4225; a=590 kt. Fictional limits VMO 285 kt IAS and MMO 0.72. Which IAS ceiling respects both, to 0.1 kt without rounding upward?', '["285,0 kt", "286,1 kt", "272,1 kt", "282,1 kt"]', '["285.0 kt", "286.1 kt", "272.1 kt", "282.1 kt"]', '282,1 kt', 'Plafond Mach : TAS = 0,72×590=424,8 ; EAS = 424,8×0,65=276,12 ; CAS = 286,12 ; IAS = 282,12. Le plafond commun est min(285;282,12), soit 282,1 sans arrondir au-dessus. 285 omet MMO ; 286,1 omet la correction CAS→IAS ; 272,1 omet de rétablir les 10 kt de compressibilité. La valeur reste dans l’intervalle de validité fourni.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'Mach ceiling: TAS = 0.72×590=424.8; EAS = 424.8×0.65=276.12; CAS = 286.12; IAS = 282.12. Common ceiling=min(285;282.12), or 282.1 without upward rounding. 285 omits MMO; 286.1 omits CAS→IAS correction; 272.1 omits restoring the 10 kt compressibility correction. The value remains within the supplied validity interval.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('17780097-0000-4000-8000-000017780097', '11dc735b-0000-4000-8000-000011dc735b', 'ATPL', 'instrumentation', 'instrumentation', 'Détecter les incohérences', 3, 3, 'Des vitesses air divergent alors que GS GPS reste stable. Quelle stratégie préserve la conduite du vol et l’analyse des sources ?', 'Airspeed indications diverge while GPS GS remains steady. Which strategy preserves flight control and source assessment?', '["Choisir la majorité d’écrans sans examiner leurs prises de pression", "Moyenner IAS et GS pour estimer une vitesse air corrigée", "Appliquer la procédure de vitesse non fiable et comparer les sources indépendantes", "Remplacer IAS par GS stable pour conserver les mêmes limitations"]', '["Choose the screen majority without tracing pressure inputs", "Average IAS and GS to estimate corrected airspeed", "Apply unreliable-airspeed procedure and compare independent sources", "Replace IAS with steady GS while retaining the same limits"]', 'Appliquer la procédure de vitesse non fiable et comparer les sources indépendantes', 'La procédure du type fournit les actions et références adaptées. GS ne mesure pas la pression dynamique ; une majorité peut partager un défaut ; une moyenne de vitesses de références différentes n’effectue aucune correction physique. La stabilité GPS ne suffit pas à identifier la source air-data défaillante ni à valider IAS ou Mach.

![ATPL_022_001](/illustrations/atpl-022-001.svg)', 'The type procedure supplies suitable actions and references. GS does not measure dynamic pressure; a majority may share a fault; averaging speeds in different reference frames performs no physical correction. Stable GPS does not identify a failed air-data source or validate IAS or Mach.

![ATPL_022_001](/illustrations/en/atpl-022-001.svg)', '["ATPL", "exam-mcq", "exam-subject:022"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Masses opérationnelles et évolution du centrage', 'Operating masses and CG evolution', '**Objectif :** Établir un bilan sur données nouvelles, identifier la contrainte limitante, lire une enveloppe interpolée et détecter un dépassement intermédiaire de centrage.

## Distinguer les étapes du bilan

![ATPL_031_001](/illustrations/atpl-031-001.svg)

Exercice fictif : masse opérationnelle sèche DOW = 30 000 kg, charge marchande = 8 000 kg. La masse sans carburant utilisable ZFM vaut 38 000 kg. Ajouter 10 000 kg de carburant bloc donne une masse au parking de 48 000 kg. Après 200 kg de roulage, la masse au décollage vaut 47 800 kg. Avec 6 000 kg de carburant trajet consommés après décollage, la masse prévue à l’atterrissage vaut 41 800 kg. Ne pas soustraire le roulage deux fois.

### Identifier le contenu de chaque masse

La DOW représente ici l’avion prêt pour le type d’exploitation considéré, hors carburant utilisable et charge marchande. Ce n’est pas simplement la masse de la structure vide. Vérifier ce que le document d’exploitation inclut déjà, pour ne pas ajouter deux fois équipage ou équipements.

Suivre une chronologie écrite : DOW + charge marchande = ZFM ; ZFM + carburant bloc = masse au parking ; parking − roulage = décollage ; décollage − trajet = atterrissage prévu. Dans cet exercice, aucune autre masse n’est ajoutée ou retirée entre ces étapes, et les consommations données sont des masses de carburant.

**Contrôle par le carburant restant :** 10 000 − 200 − 6 000 = 3 800 kg. ZFM 38 000 + restant 3 800 = **41 800 kg**, identique au calcul par soustractions successives. Déduire encore 200 kg au stade atterrissage compterait le roulage deux fois.

Les 3 800 kg restants ne démontrent pas à eux seuls le respect des réserves réglementaires : ce chapitre vérifie un bilan de masses. Les allocations carburant et les hypothèses opérationnelles demandent leur propre contrôle.

## Vérifier chaque limitation

Limites fictives : maximum ZFM 39 000 kg, décollage 49 000 kg, atterrissage 42 000 kg. Le bilan initial respecte ces trois plafonds de masse, sans prouver la conformité des performances ou du centrage. À carburant inchangé, ajouter une charge ne peut dépasser la plus petite marge restante : 1 000, 1 200 et 200 kg respectivement. La limite d’atterrissage restreint donc l’ajout à 200 kg dans cet exercice. Des limites opérationnelles peuvent être plus restrictives que les maxima structuraux.

### Trouver la contrainte qui commande la décision

Écrire les trois inégalités plutôt que d’additionner les marges. Une charge supplémentaire p, à carburant bloc, roulage et trajet inchangés, impose p ≤ 1 000 kg, p ≤ 1 200 kg et p ≤ 200 kg. Il faut satisfaire les trois simultanément, donc **p ≤ 200 kg**. Une moyenne de ces marges n’a pas de sens opérationnel.

**Sensibilité au carburant :** si l’on ajoute séparément 400 kg de carburant bloc, avec mêmes consommations, la ZFM reste 38 000 kg, le décollage passe à 48 200 kg et l’atterrissage à 42 200 kg. Le décollage respecte 49 000 kg, mais l’arrivée dépasse 42 000 kg de 200 kg. Ces seules données ne permettent pas de choisir quelle allocation carburant réduire : il faut conserver les exigences de carburant et recalculer le scénario.

**Cas autonome :** DOW 30 000 kg, charge 7 500 kg, bloc 10 000 kg, roulage 200 kg, trajet 6 000 kg, mêmes plafonds. ZFM 37 500, décollage 47 300, arrivée 41 300 kg ; marges 1 500, 1 700 et 700 kg. Le plafond limitant pour un ajout de charge est donc **700 kg**, sous les hypothèses fixées et les autres contraintes.

### Ajouter une limite de performance au bilan

Reprendre le cas autonome à 7 500 kg de charge, dont la masse au décollage est 47 300 kg. Si une limite de performance fictive impose 47 600 kg, la marge supplémentaire vaut **300 kg**. Elle est plus faible que les 700 kg permis par les trois seuls plafonds structuraux. Ajouter la nouvelle contrainte à la liste et reprendre le minimum ; ne pas remplacer arbitrairement tous les autres contrôles par celui du décollage.

Si l’exercice impose des consommations inchangées, les utiliser comme telles. Une exploitation réelle doit réévaluer les consommations et performances lorsque le chargement change : la constance du carburant trajet est ici une hypothèse de calcul, pas une règle générale.

## Recalculer le centrage après consommation

Exercice de centrage indépendant : masse 10 000 kg, centrage à 5,00 m du datum ; moment total 50 000 kg·m. Consommer 1 000 kg de carburant au bras constant 6,00 m retire 6 000 kg·m. Le nouveau centrage est 44 000 / 9 000 = 4,889 m : il avance, car la masse retirée était derrière le centrage initial. Ne pas déduire une direction générale du seul mot « consommation » : elle dépend du bras et de la séquence des réservoirs.

### Prévoir le sens avant de calculer

Dans cet exercice indépendant, les bras augmentent vers l’arrière. Au départ, 10 000 × 5 = 50 000 kg·m. Retirer 1 000 kg à 6 m laisse 44 000 kg·m et 9 000 kg. Le nouveau CG 4,8889… m est inférieur à 5 m, ce qui confirme le déplacement vers l’avant attendu.

**Contre-exemple :** repartir du même état initial mais retirer les 1 000 kg au bras 4 m. Le nouveau CG est (50 000 − 4 000)/9 000 = **5,1111 m** : il recule. La consommation ne fait donc pas toujours avancer le CG. Il faut connaître le réservoir, son bras et la séquence de consommation.

Ne pas réutiliser le bilan de 47 800 kg pour ce cas de 10 000 kg : les deux exercices sont indépendants. Dans un calcul réel, suivre la méthode de réservoir applicable, notamment si le bras varie avec la quantité. Vérifier les états intermédiaires pertinents ; des extrémités conformes ne prouvent pas automatiquement que tout le chemin de consommation l’est.

### Combiner chargement et consommation

**Exemple distinct :** état initial 12 000 kg au CG 5 m, soit 60 000 kg·m. Déplacer 300 kg du bras 7 m au bras 4 m enlève 900 kg·m sans changer la masse. Consommer ensuite 1 000 kg au bras constant 6 m enlève 1 000 kg et 6 000 kg·m. Totaux finaux : 11 000 kg et 53 100 kg·m ; CG = **4,827 m** arrondi.

Une ligne par modification évite de soustraire la charge déplacée de la masse totale ou d’oublier son ancien moment. Pour plusieurs réservoirs, sommer séparément les masses et les moments consommés ; le bras moyen du carburant retiré peut être en avant, en arrière ou exactement au CG initial. Le résultat final n’exonère pas du contrôle des états intermédiaires pertinents.

## Exprimer le centrage en pourcentage de corde

La position en pourcentage de corde aérodynamique moyenne vaut 100 × (bras CG − bras du bord d’attaque de la MAC) / longueur MAC. Exemple : CG 5,00 m, bord d’attaque 4,00 m, MAC 4,00 m : 25 %. Un centrage à 4,80 m donne 20 %. Comparer masse et centrage à l’enveloppe applicable à chaque phase, pas uniquement au départ. La concordance d’un pourcentage ne dispense pas de vérifier la référence, la configuration et les limites propres à l’avion.

### Vérifier une conversion dans les deux sens

À 25 %MAC, retrouver le bras : 4,00 + 0,25 × 4,00 = **5,00 m**. Le pourcentage décrit une position à l’intérieur d’une corde de référence ; il ne représente pas une fraction de la longueur totale de l’avion. Une valeur de 20 signifie 20 %, soit 0,20 dans la formule inverse.

**Application nouvelle :** bord d’attaque à 3,20 m, MAC de 2 m, CG à 3,70 m. Le résultat vaut 100 × 0,50/2 = **25 %**, mais le bras n’est pas 5 m. Un même pourcentage sur deux avions ou deux références ne prouve donc pas une même position en mètres.

Avant de conclure, contrôler les unités et le datum, les définitions de masse, la masse correspondant à l’enveloppe et les limitations du cas. Séparer explicitement le résultat arithmétique, le respect des plafonds présentés et les vérifications opérationnelles qui restent nécessaires.

### Lire une enveloppe et vérifier la séquence
Enveloppe fictive de cet exercice : masse autorisée de 8 000 à 12 000 kg inclus ; limite arrière 35 %MAC ; limite avant linéaire de 15 % à 8 000 kg à 25 % à 12 000 kg. Les limites sont incluses. Cette enveloppe sert uniquement à apprendre la lecture ; elle n''appartient à aucun avion réel.

Pour une masse intermédiaire M, limite avant = 15 + (M − 8 000)/4 000 × 10, exprimée en points de pourcentage. À 9 500 kg, elle vaut 18,75 %MAC. Un CG à 22 % est à l''intérieur horizontalement et la masse est admise ; un CG à 18 % est trop avant. Lire la limite à la masse du point, pas à la masse initiale ni à la seule valeur minimale 15 %.

Tracer les états successifs dans le même repère. Si une séquence consomme d''abord du carburant situé en avant du CG puis du carburant arrière, un déplacement temporaire vers l''arrière peut être suivi d''un retour. Deux extrémités à l''intérieur ne prouvent donc pas l''acceptabilité de l''état intermédiaire. Pour chaque ligne, recalculer masse, moment, bras, %MAC puis limites. Les bras constants des exercices sont une hypothèse ; utiliser les données réelles du réservoir si son bras varie.

**Auto-évaluation :** à 11 000 kg, quelle est la limite avant ? 22,5 %MAC. Un point à 21 % échoue malgré une masse inférieure au maximum. Dans les questions, la masse, le centrage et les séquences changent ; tracer avant de conclure et ne pas arrondir assez tôt pour faire entrer un point hors limite.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 031 comporte 25 questions en 75 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — programme Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA Weight and Balance Handbook — principes techniques](https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf)

**Support de révision ATPL(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** Build a balance from new inputs, identify the limiting constraint, read an interpolated envelope and detect intermediate CG exceedance.

## Distinguish mass stages

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)

Fictional exercise: dry operating mass DOW = 30,000 kg, traffic load = 8,000 kg. Zero-fuel mass ZFM is 38,000 kg. Adding 10,000 kg block fuel gives 48,000 kg ramp mass. After 200 kg taxi fuel, take-off mass is 47,800 kg. With 6,000 kg trip fuel consumed after take-off, planned landing mass is 41,800 kg. Do not subtract taxi fuel twice.

### Identify what each mass includes

DOW here represents the aircraft ready for the specified operation, excluding usable fuel and traffic load. It is not simply the mass of an empty structure. Check what the operating document already includes to avoid adding crew or equipment twice.

Write the chronology: DOW + traffic load = ZFM; ZFM + block fuel = ramp mass; ramp minus taxi fuel = take-off mass; take-off minus trip fuel = planned landing mass. In this exercise, no other mass is added or removed between stages, and supplied consumptions are fuel masses.

**Cross-check using remaining fuel:** 10,000 − 200 − 6,000 = 3,800 kg. ZFM 38,000 + remaining 3,800 = **41,800 kg**, matching sequential subtraction. Subtracting another 200 kg at landing would count taxi fuel twice.

The remaining 3,800 kg alone does not establish regulatory reserve compliance: this chapter checks a mass balance. Fuel allocations and operational assumptions require their own checks.

## Check every limit

Fictional limits: maximum ZFM 39,000 kg, take-off 49,000 kg, landing 42,000 kg. The initial balance satisfies these three mass ceilings without establishing performance or CG compliance. With unchanged fuel quantities, added payload cannot exceed the smallest remaining margin: 1,000, 1,200 and 200 kg respectively. Landing mass therefore limits the addition to 200 kg in this exercise. Operational limits may be more restrictive than structural maxima.

### Find the constraint that controls the decision

Write the three inequalities instead of adding margins. Additional traffic load p, with unchanged block, taxi and trip fuel, requires p ≤ 1,000 kg, p ≤ 1,200 kg and p ≤ 200 kg. All must hold together, so **p ≤ 200 kg**. Averaging the margins has no operational meaning.

**Fuel sensitivity:** separately adding 400 kg of block fuel with unchanged consumption keeps ZFM at 38,000 kg, raises take-off to 48,200 kg and landing to 42,200 kg. Take-off meets 49,000 kg, but arrival exceeds 42,000 kg by 200 kg. These inputs alone cannot determine which fuel allocation to reduce: fuel requirements must remain satisfied and the scenario must be recalculated.

**Independent case:** DOW 30,000 kg, traffic load 7,500 kg, block 10,000 kg, taxi 200 kg, trip 6,000 kg, same ceilings. ZFM 37,500, take-off 47,300, arrival 41,300 kg; margins 1,500, 1,700 and 700 kg. The limiting ceiling for added traffic load is therefore **700 kg**, subject to fixed assumptions and other constraints.

### Add a performance limit to the balance

Return to the independent case with 7,500 kg traffic load and take-off mass 47,300 kg. If a fictional performance limit imposes 47,600 kg, the additional margin is **300 kg**. It is smaller than the 700 kg allowed by the three structural ceilings alone. Add the new constraint and take the minimum again; do not arbitrarily replace all other checks with the take-off check.

If the exercise specifies unchanged consumption, use that assumption. Real operations must reassess consumption and performance after loading changes: constant trip fuel is a calculation assumption here, not a general rule.

## Recalculate CG after fuel burn

Independent CG exercise: mass 10,000 kg, CG 5.00 m from datum; total moment 50,000 kg·m. Burning 1,000 kg fuel at constant arm 6.00 m removes 6,000 kg·m. New CG is 44,000 / 9,000 = 4.889 m: it moves forward because the removed mass was aft of the initial CG. Fuel burn alone does not define a universal direction: it depends on arm and tank sequence.

### Predict direction before calculating

In this independent exercise, arms increase aft. Initially, 10,000 × 5 = 50,000 kg·m. Removing 1,000 kg at 6 m leaves 44,000 kg·m and 9,000 kg. New CG 4.8889… m is below 5 m, confirming the expected forward movement.

**Counterexample:** start from the same initial condition but remove 1,000 kg at arm 4 m. New CG is (50,000 − 4,000)/9,000 = **5.1111 m**: it moves aft. Fuel burn therefore does not always move CG forward. Tank, arm and consumption sequence must be known.

Do not reuse the 47,800 kg balance for this 10,000 kg case: the exercises are independent. For a real calculation, use the applicable tank method, especially if arm varies with quantity. Check relevant intermediate conditions; compliant endpoints do not automatically prove the entire consumption path is compliant.

### Combine loading and consumption

**Separate example:** initial state 12,000 kg at CG 5 m, giving 60,000 kg·m. Moving 300 kg from arm 7 m to 4 m removes 900 kg·m without changing mass. Then burning 1,000 kg at constant arm 6 m removes 1,000 kg and 6,000 kg·m. Final totals: 11,000 kg and 53,100 kg·m; CG = **4.827 m** rounded.

One entry per change prevents subtracting moved load from total mass or forgetting its old moment. For multiple tanks, add consumed masses and moments separately; average arm of removed fuel may be forward of, aft of or exactly at initial CG. The final result does not remove the need to check relevant intermediate conditions.

## Express CG as percentage MAC

CG as a percentage of mean aerodynamic chord is 100 × (CG arm − MAC leading-edge arm) / MAC length. Example: CG 5.00 m, leading edge 4.00 m, MAC 4.00 m: 25%. A CG at 4.80 m gives 20%. Check mass and CG against the envelope applicable to every phase, not just departure. A matching percentage does not remove the need to verify datum, configuration and aircraft-specific limits.

### Check a conversion in both directions

At 25% MAC, recover the arm: 4.00 + 0.25 × 4.00 = **5.00 m**. The percentage describes position along a reference chord; it is not a fraction of total aircraft length. A value of 20 means 20%, or 0.20 in the inverse formula.

**New application:** leading edge 3.20 m, MAC length 2 m, CG 3.70 m. The result is 100 × 0.50/2 = **25%**, but the arm is not 5 m. The same percentage on different aircraft or references therefore does not establish the same position in metres.

Before concluding, check units and datum, mass definitions, the mass relevant to the envelope and case limitations. Explicitly separate the arithmetic result, compliance with the presented ceilings and remaining operational checks.

### Read an envelope and check the sequence
Fictional exercise envelope: permitted mass from 8,000 to 12,000 kg inclusive; aft limit 35% MAC; forward limit linear from 15% at 8,000 kg to 25% at 12,000 kg. Boundaries are included. This teaching envelope belongs to no real aircraft.

At intermediate mass M, forward limit = 15 + (M − 8,000)/4,000 × 10 in percentage points. At 9,500 kg it is 18.75% MAC. A CG of 22% is horizontally inside and the mass is permitted; 18% is too far forward. Read the limit at the point''s actual mass, not the initial mass or only the minimum value of 15%.

Plot successive states on the same axes. Burning fuel forward of CG and then aft fuel can produce a temporary aft movement followed by return. Two endpoints inside therefore do not prove an acceptable intermediate state. For every row, recalculate mass, moment, arm, %MAC and limits. Constant tank arms are an exercise assumption; use actual tank data when the arm varies.

**Self-check:** at 11,000 kg, what is the forward limit? 22.5% MAC. A point at 21% fails despite mass below the maximum. Questions change mass, CG and sequences; plot before concluding and do not round early enough to move an outside point inside.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 031 has 25 questions in 75 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/sites/faa.gov/files/2023-09/Weight_Balance_Handbook.pdf)

**ATPL(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 55, '["ATPL", "mcq-four-options"]', '["Établir un bilan sur données nouvelles, identifier la contrainte limitante, lire une enveloppe interpolée et détecter un dépassement intermédiaire de centrage."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08208cb9-0000-4000-8000-000008208cb9', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Distinguer les étapes du bilan', 3, 3, 'DOW 28 000 kg, charge marchande 6 500 kg, carburant utilisable bloc 9 000 kg. ZFM ?', 'DOW 28,000 kg, traffic load 6,500 kg, usable block fuel 9,000 kg. ZFM?', '["34 500 kg", "43 500 kg", "28 000 kg", "37 000 kg"]', '["34,500 kg", "43,500 kg", "28,000 kg", "37,000 kg"]', '34 500 kg', 'ZFM = 28 000 + 6 500 = 34 500 kg. 43 500 ajoute le bloc ; 28 000 oublie la charge ; 37 000 ajoute le carburant à la place de la charge. Identifier le contenu avant l''addition.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'ZFM = 28,000 + 6,500 = 34,500 kg. 43,500 adds block fuel; 28,000 omits load; 37,000 adds fuel instead of load. Identify components before adding.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08208cba-0000-4000-8000-000008208cba', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Distinguer les étapes du bilan', 3, 3, 'DOW 28 000 kg, charge 6 500 kg, bloc 9 000 kg, roulage 150 kg. Masse au parking avant roulage ?', 'DOW 28,000 kg, load 6,500 kg, block fuel 9,000 kg, taxi 150 kg. Ramp mass before taxi?', '["43 350 kg", "43 650 kg", "34 500 kg", "43 500 kg"]', '["43,350 kg", "43,650 kg", "34,500 kg", "43,500 kg"]', '43 500 kg', '28 000 + 6 500 + 9 000 = 43 500. Le bloc inclut le carburant de roulage : ni le soustraire avant cette phase, ni l''ajouter une seconde fois. 34 500 est la ZFM.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', '28,000 + 6,500 + 9,000 = 43,500. Block fuel includes taxi fuel: neither subtract it before taxi nor add it twice. 34,500 is ZFM.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08208cbb-0000-4000-8000-000008208cbb', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Distinguer les étapes du bilan', 3, 3, 'DOW 28 000 kg, charge 6 500 kg, bloc 9 000 kg dont 150 consommés au roulage. Masse au décollage ?', 'DOW 28,000 kg, load 6,500 kg, block fuel 9,000 kg including 150 consumed in taxi. Take-off mass?', '["43 200 kg", "43 650 kg", "43 350 kg", "43 500 kg"]', '["43,200 kg", "43,650 kg", "43,350 kg", "43,500 kg"]', '43 350 kg', 'Parking 43 500 moins 150 = 43 350 kg. 43 200 retire le roulage deux fois ; 43 650 l''ajoute au lieu de le consommer. Conserver la chronologie des états.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'Ramp 43,500 minus 150 = 43,350 kg. 43,200 subtracts taxi twice; 43,650 adds rather than burns it. Preserve state chronology.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08208cbc-0000-4000-8000-000008208cbc', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Distinguer les étapes du bilan', 3, 3, 'Décollage 43 350 kg ; carburant trajet après décollage 5 500 kg ; roulage antérieur 150 kg. Masse prévue à l''atterrissage ?', 'Take-off mass 43,350 kg; trip fuel after take-off 5,500 kg; previous taxi fuel 150 kg. Planned landing mass?', '["43 200 kg", "37 850 kg", "37 700 kg", "38 000 kg"]', '["43,200 kg", "37,850 kg", "37,700 kg", "38,000 kg"]', '37 850 kg', '43 350 − 5 500 = 37 850. Le roulage est déjà compris dans l''état de départ au décollage ; le retirer ou le rajouter change à tort la référence. 43 200 ne retire que le roulage, pas le trajet.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', '43,350 − 5,500 = 37,850. Taxi is already accounted for in take-off mass; subtracting or adding it changes the reference incorrectly. 43,200 removes only taxi, not trip fuel.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0820907e-0000-4000-8000-00000820907e', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Vérifier chaque limitation', 3, 3, 'États initiaux ZFM/décollage/arrivée : 34 500/43 350/37 850 kg. Plafonds : 36 000/45 000/39 000 kg. Ajout de charge 1 400 kg, carburants inchangés. Dépassement ?', 'Initial ZFM/take-off/landing: 34,500/43,350/37,850 kg. Ceilings: 36,000/45,000/39,000 kg. Add 1,400 kg load, fuel unchanged. Exceedance?', '["Atterrissage de 250 kg", "ZFM de 100 kg", "Décollage de 250 kg", "Aucun dépassement"]', '["Landing by 250 kg", "ZFM by 100 kg", "Take-off by 250 kg", "No exceedance"]', 'Atterrissage de 250 kg', 'Nouveaux états 35 900/44 750/39 250 : seule l''arrivée dépasse, de 250. Une marge restante au décollage ne compense pas l''arrivée ; chaque plafond s''applique à son état.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'New states 35,900/44,750/39,250: only landing exceeds, by 250. Remaining take-off margin cannot compensate for landing exceedance; each ceiling applies to its state.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('0820907f-0000-4000-8000-00000820907f', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Vérifier chaque limitation', 3, 3, 'DOW 28 000, charge 6 500, bloc 9 000, roulage 150, trajet 5 500 kg. Maxima ZFM/décollage/arrivée 36 000/45 000/39 000 ; limite de performance au décollage 43 800 kg. Ajout maximal de charge, carburants inchangés ?', 'DOW 28,000, load 6,500, block 9,000, taxi 150, trip 5,500 kg. ZFM/take-off/landing maxima 36,000/45,000/39,000; take-off performance limit 43,800 kg. Maximum added load with fuel unchanged?', '["1 150 kg", "1 500 kg", "1 650 kg", "450 kg"]', '["1,150 kg", "1,500 kg", "1,650 kg", "450 kg"]', '450 kg', 'États 34 500/43 350/37 850. Marges structurales 1 500/1 650/1 150 ; marge de performance 450. Le minimum des quatre vaut 450 ; prendre 1 150 ignorerait la performance.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'States 34,500/43,350/37,850. Structural margins 1,500/1,650/1,150; performance margin 450. The minimum is 450; choosing 1,150 ignores performance.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08209080-0000-4000-8000-000008209080', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Vérifier chaque limitation', 3, 3, 'ZFM 34 500, bloc 9 000, roulage 150, trajet 5 500 kg. Ajouter 1 600 kg de bloc, consommations inchangées. Plafonds ZFM/décollage/arrivée 36 000/45 000/39 000. Retrait minimal de charge selon ces trois plafonds ?', 'ZFM 34,500, block 9,000, taxi 150, trip 5,500 kg. Add 1,600 kg block fuel with unchanged consumption. ZFM/take-off/landing ceilings 36,000/45,000/39,000. Minimum load removal under these three ceilings?', '["1 150 kg", "1 600 kg", "450 kg", "50 kg"]', '["1,150 kg", "1,600 kg", "450 kg", "50 kg"]', '450 kg', 'Avec ajout : décollage 44 950, arrivée 39 450, ZFM inchangée. Il faut enlever 450 kg de charge pour l''arrivée ; 50 est la marge de décollage, pas le retrait requis. Enlever tout le carburant ajouté comme charge serait excessif.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'After addition: take-off 44,950, landing 39,450, ZFM unchanged. Remove 450 kg load for landing; 50 is take-off margin, not required removal. Removing load equal to all added fuel would be excessive.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08209081-0000-4000-8000-000008209081', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Vérifier chaque limitation', 3, 3, 'Marges ZFM/décollage/arrivée : 1 500/1 650/1 150 kg. Carburants inchangés, aucun autre plafond fourni : ajout maximal de charge selon ces marges ?', 'ZFM/take-off/landing margins: 1,500/1,650/1,150 kg. Fuel unchanged, no other ceiling provided: maximum added load under these margins?', '["4 300 kg", "1 150 kg", "1 500 kg", "1 650 kg"]', '["4,300 kg", "1,150 kg", "1,500 kg", "1,650 kg"]', '1 150 kg', 'Chaque kilogramme ajouté doit satisfaire les trois plafonds ; retenir 1 150. La somme 4 300 cumule des marges qui ne sont pas interchangeables ; les deux autres choix excèdent la marge d''arrivée.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'Every added kilogram must meet all three ceilings; choose 1,150. Summing to 4,300 treats non-interchangeable margins as additive; the other values exceed landing margin.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08209082-0000-4000-8000-000008209082', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Vérifier chaque limitation', 3, 3, 'Masse au décollage 47 800 kg, maximum structural 49 000 kg, limite de performance du cas 46 500 kg. Conclusion ?', 'Take-off mass 47,800 kg, structural maximum 49,000 kg, case performance limit 46,500 kg. Conclusion?', '["Maximum structural respecté, limite de performance dépassée", "Les deux limites sont respectées", "Maximum structural dépassé, limite de performance respectée", "La moyenne des deux limites autorise le départ"]', '["Structural maximum met, performance limit exceeded", "Both limits are met", "Structural maximum exceeded, performance limit met", "The average of both limits permits departure"]', 'Maximum structural respecté, limite de performance dépassée', 'La limite de performance 46 500 kg est plus restrictive que le maximum structural 49 000 kg. 47 800 kg respecte ce dernier mais dépasse la limite de performance de 1 300 kg.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'The 46,500 kg performance limit is more restrictive than the 49,000 kg structural maximum. 47,800 kg meets the latter but exceeds the performance limit by 1,300 kg.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('08209444-0000-4000-8000-000008209444', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Recalculer le centrage après consommation', 3, 3, 'État initial 10 000 kg au CG 5,00 m. On déplace 200 kg du bras 7,00 m au bras 3,00 m, puis consomme 1 000 kg au bras constant 6,00 m. Même datum, aucun autre changement : CG final arrondi à 0,001 m ?', 'Initial state 10,000 kg at CG 5.00 m. Move 200 kg from arm 7.00 m to 3.00 m, then burn 1,000 kg at constant arm 6.00 m. Common datum, no other change: final CG rounded to 0.001 m?', '["4,889 m", "4,320 m", "4,978 m", "4,800 m"]', '["4.889 m", "4.320 m", "4.978 m", "4.800 m"]', '4,800 m', 'Moment initial 50 000 ; déplacement 200 × (3 − 7) = −800 ; consommation −6 000 kg·m. Moment final 43 200, masse 9 000 : CG 4,800 m. 4,889 oublie le déplacement, 4,320 conserve la masse initiale, 4,978 inverse le signe du déplacement.

![ATPL_031_001](/illustrations/mass-balance-method.svg)', 'Initial moment 50,000; shift 200 × (3 − 7) = −800; fuel burn −6,000 kg·m. Final moment 43,200, mass 9,000: CG 4.800 m. 4.889 ignores the shift, 4.320 retains initial mass, 4.978 reverses the shift sign.

![ATPL_031_001](/illustrations/en/mass-balance-method.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7bf1f374-0000-4000-8000-00007bf1f374', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Recalculer le centrage après consommation', 3, 3, 'État initial 10 000 kg au CG 5,00 m. On consomme 500 kg d’un réservoir au bras constant 6,00 m et 500 kg d’un autre au bras constant 4,00 m. Même datum, aucun autre changement : CG final ?', 'Initial state 10,000 kg at CG 5.00 m. Burn 500 kg from a tank at constant arm 6.00 m and 500 kg from another at constant arm 4.00 m. Common datum, no other change: final CG?', '["5,111 m", "4,500 m", "5,000 m", "4,889 m"]', '["5.111 m", "4.500 m", "5.000 m", "4.889 m"]', '5,000 m', 'Moment retiré : 500 × 6 + 500 × 4 = 5 000 kg·m. CG = (50 000 − 5 000)/(10 000 − 1 000) = 5,000 m. Le bras moyen du carburant consommé vaut le CG initial. Les valeurs 4,889 et 5,111 supposent à tort toute la consommation dans un seul réservoir.

![ATPL_031_001](/illustrations/mass-balance-method.svg)', 'Removed moment: 500 × 6 + 500 × 4 = 5,000 kg·m. CG = (50,000 − 5,000)/(10,000 − 1,000) = 5.000 m. Average arm of burned fuel equals initial CG. 4.889 and 5.111 incorrectly put all fuel burn in one tank.

![ATPL_031_001](/illustrations/en/mass-balance-method.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7bf1f375-0000-4000-8000-00007bf1f375', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Recalculer le centrage après consommation', 3, 3, 'Enveloppe fictive jointe : masse 8 000–12 000 kg, limite avant linéaire de 15 à 25 %MAC, arrière 35 %. À 10 000 kg et 19 %MAC, quel diagnostic ?

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'Attached fictional envelope: mass 8,000–12,000 kg, forward limit linear from 15 to 25% MAC, aft limit 35%. At 10,000 kg and 19% MAC, what follows?

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["Masse excessive de 2 000 kg", "Masse admise, CG un point de pourcentage trop avant", "Conforme parce que 19 est entre 15 et 35", "CG un point de pourcentage trop arrière"]', '["Mass excessive by 2,000 kg", "Mass permitted, CG one percentage point too far forward", "Compliant because 19 is between 15 and 35", "CG one percentage point too far aft"]', 'Masse admise, CG un point de pourcentage trop avant', 'À 10 000 kg, fraction (10 000−8 000)/4 000 = 0,5 ; limite avant 15+0,5×10 = 20 %. Le CG 19 % est un point trop avant. Utiliser 15 % lirait la limite d''une autre masse.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'At 10,000 kg, fraction (10,000−8,000)/4,000 = 0.5; forward limit 15+0.5×10 = 20%. CG 19% is one point too far forward. Using 15% reads the limit for a different mass.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7bf1f376-0000-4000-8000-00007bf1f376', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Recalculer le centrage après consommation', 3, 3, 'Même enveloppe fictive. Départ 10 000 kg, CG 4,60 m ; LEMAC 4 m, MAC 2 m. Consommer d''abord 1 000 kg au bras 2 m, puis 1 000 kg au bras 7 m ; bras constants. Quel état est hors enveloppe parmi départ, après premier réservoir, fin ?

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'Same fictional envelope. Start 10,000 kg, CG 4.60 m; LEMAC 4 m, MAC 2 m. Burn 1,000 kg at arm 2 m, then 1,000 kg at arm 7 m; constant arms. Which of start, after first tank and final states is outside?

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["Seulement après le premier réservoir", "Seulement le départ", "Seulement l''état final", "Aucun, puisque départ et fin sont conformes"]', '["Only after the first tank", "Only the start", "Only the final state", "None, because start and finish comply"]', 'Seulement après le premier réservoir', 'Départ : 30 % à 10 000 kg, admis. Après premier retrait : 44 000/9 000 = 4,889 m, soit 44,44 %, au-delà de 35. Fin : 37 000/8 000 = 4,625 m, soit 31,25 %, admis. Des extrémités conformes masquent ici un dépassement intermédiaire.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'Start: 30% at 10,000 kg, inside. After first burn: 44,000/9,000 = 4.889 m, or 44.44%, beyond 35. Final: 37,000/8,000 = 4.625 m, or 31.25%, inside. Compliant endpoints conceal an intermediate exceedance.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7bf267d6-0000-4000-8000-00007bf267d6', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Exprimer le centrage en pourcentage de corde', 3, 3, 'CG 3,65 m, LEMAC 3,00 m, longueur MAC 2,60 m. Position en %MAC ?', 'CG 3.65 m, LEMAC 3.00 m, MAC length 2.60 m. Position in %MAC?', '["140,4 %", "65 %", "0,25 %", "25 %"]', '["140.4%", "65%", "0.25%", "25%"]', '25 %', '100 × (3,65−3,00)/2,60 = 25 %. 140,4 omet LEMAC ; 65 omet la division par la longueur ; 0,25 omet la conversion du rapport en pourcentage.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', '100 × (3.65−3.00)/2.60 = 25%. 140.4 omits LEMAC; 65 omits division by length; 0.25 omits conversion of ratio to percentage.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('7bf267d7-0000-4000-8000-00007bf267d7', '13833479-0000-4000-8000-000013833479', 'ATPL', 'mass_and_balance', 'mass_and_balance', 'Exprimer le centrage en pourcentage de corde', 3, 3, 'Enveloppe fictive jointe. Masse 9 000 kg, moment 41 400 kg·m, LEMAC 4 m, MAC 2 m. Quelle conclusion correspond à ce seul contrôle masse/centrage ?

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'Attached fictional envelope. Mass 9,000 kg, moment 41,400 kg·m, LEMAC 4 m, MAC 2 m. What follows from this mass/CG check alone?

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["CG 30 %MAC, trop avant car limite avant 35 %", "CG 20 %MAC, conforme à toutes les exigences du vol", "CG 30 %MAC, dans les limites 17,5–35 % de cette masse", "CG 230 %MAC, trop arrière"]', '["CG 30% MAC, too far forward because forward limit is 35%", "CG 20% MAC, compliant with every flight requirement", "CG 30% MAC, within this mass''s 17.5–35% limits", "CG 230% MAC, too far aft"]', 'CG 30 %MAC, dans les limites 17,5–35 % de cette masse', 'Bras = 41 400/9 000 = 4,60 m ; %MAC = 100×0,60/2 = 30. Limite avant à 9 000 : 15+1 000/4 000×10 = 17,5 %. Masse et CG sont admis dans cette enveloppe ; performances, carburant et états ultérieurs restent des contrôles distincts.

![ATPL_031_001](/illustrations/atpl-031-001.svg)', 'Arm = 41,400/9,000 = 4.60 m; %MAC = 100×0.60/2 = 30. Forward limit at 9,000: 15+1,000/4,000×10 = 17.5%. Mass and CG meet this envelope; performance, fuel and later states remain separate checks.

![ATPL_031_001](/illustrations/en/atpl-031-001.svg)', '["ATPL", "exam-mcq", "exam-subject:031"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO lessons (id, license, category, theme, title_fr, title_en, content_fr, content_en, difficulty, order_index, level, duration_minutes, tags, learning_objectives) VALUES
('18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Coordonnées, routes et temps UTC', 'Coordinates, tracks and UTC', '**Objectif :** L’élève peut transformer un dossier de coordonnées en distances, calculer caps et vitesses sol avec le vent, réviser une arrivée UTC et préciser les limites du modèle.

## Lire les coordonnées

![ATPL_061_001](/illustrations/atpl-061-001.svg)

La latitude mesure l’angle au nord ou au sud de l’équateur ; la longitude l’angle à l’est ou à l’ouest du méridien origine. Dans le modèle sphérique d’exercice, 1 minute de latitude vaut environ 1 NM ; 1 degré de latitude vaut 60 NM. Deux points du même méridien séparés de 2°30′ de latitude sont distants d’environ 150 NM. Ne pas appliquer directement cette règle à une différence de longitude hors de l’équateur.

### Lire avant de calculer
Convertir degrés/minutes par degrés + minutes/60, ou travailler entièrement en minutes d’arc. Les minutes ne sont pas des centièmes de degré. Identifier les hémisphères et le trajet imposé : à longitude constante, une latitude nord croissante correspond à une route vraie vers le nord. Les coordonnées fixent des points, pas une durée ni une route autorisée. Les distances du chapitre utilisent une sphère d’exercice ; une route opérationnelle demande les données et contraintes appropriées.

## Distance sur un parallèle

Sur un parallèle de latitude φ, distance ≈ 60 × différence de longitude en degrés × cos φ, en NM. À 60° de latitude, cos φ = 0,5 : 4° de longitude représentent 120 NM le long du parallèle. Cette distance n’est généralement pas celle de l’orthodromie entre les points. Vérifier le passage du méridien 180° : entre 179°E et 179°W, le petit écart est 2°, pas 358°.

### Pourquoi le cosinus ?
Le rayon du cercle parallèle vaut R cos φ : sa circonférence et la longueur d’un degré de longitude diminuent donc avec cos φ. La latitude reste constante sur la branche considérée. Ne pas appliquer cette formule seule à deux points de latitudes différentes ni remplacer une orthodromie par le parallèle. Dans un dossier à plusieurs branches, calculer chaque distance selon sa géométrie, puis utiliser sa propre vitesse sol. Conserver les décimales jusqu’à l’arrondi final des horaires.

## Orthodromie et loxodromie

Sur une sphère, l’arc mineur de grand cercle donne la plus courte distance entre deux points non antipodaux. Une loxodromie coupe les méridiens sous un angle constant : sa route vraie est constante. Sur une projection de Mercator, elle apparaît droite, alors qu’une orthodromie est généralement courbe. Les méridiens et l’équateur sont des cas particuliers de grands cercles. Pour une route orthodromique, la route vraie change généralement en cours de trajet.

### Géométrie et exécution d’une route
La loxodromie fixe la route vraie au sol, pas le cap de l’avion : un vent changeant impose d’ajuster le cap pour rester sur cette route. Sur une orthodromie, même le vent inchangé doit être recomposé par rapport à la route locale qui varie. Une ligne droite sur Mercator ne prouve ni une distance minimale ni un temps minimal. Un passage imposé par un point intermédiaire ne peut pas être supprimé par un argument de plus courte distance ; les coordonnées seules ne permettent pas de conclure à une clairance ou à l’absence d’obstacles.

## Conventions de cap et temps

Dans les exercices, route magnétique = route vraie − déclinaison Est, ou + déclinaison Ouest ; normaliser entre 000° et 359°. Calculer le cap vrai avec un vent exprimé en référence vraie, puis convertir ce cap en magnétique ; ne pas confondre cap et route. Pour UTC, conserver la date lors du passage de minuit : 23:40 + 1 h 35 = 01:15 le lendemain. La rotation terrestre de 15° par heure donne une différence de temps solaire, pas automatiquement le fuseau civil, qui suit des choix administratifs.

### Construire le triangle, puis le journal de navigation
Le vecteur sol est la somme du vecteur air et du vent. Le vent est nommé par sa **provenance** : un vent du nord pousse vers le sud. Dans les exercices, directions du vent et routes sont vraies, TAS et vent constants par branche. Orienter le nez vers le vent pour annuler le déplacement traversier.

En composantes le long de la route : noter Wtr le vent **vers la droite** (signé) et Wlong le vent dans le sens de la route (positif arrière, négatif face). Avec δ = cap vrai − route vraie, TAS sin δ = −Wtr. Sur la solution de marche avant, GS = TAS cos δ + Wlong. Il faut |Wtr|<TAS et GS>0 pour cette solution. Pour un vent purement traversier de module W, |δ|=arcsin(W/TAS), GS=√(TAS²−W²) ; pour un vent aligné, δ=0 et GS=TAS±W. Ne pas retrancher un vent traversier entier à TAS. Utiliser la calculatrice en degrés.

**Exemple guidé indépendant :** branche de 84 NM vers l’ouest, TAS 160 kt, vent provenant du 000° vrai à 32 kt, déclinaison 5° Est. Le vent pousse vers le sud ; le nez doit viser au nord de l’ouest. δ=+arcsin(32/160)=+11,54° ; cap vrai 281,54°, cap magnétique 276,54°. GS=√(160²−32²)=156,77 kt ; durée=60×84/156,77=32,15 min. Contrôle vectoriel : la composante air vers le nord vaut 32 kt et annule le vent ; la composante restante est vers l’ouest. Une déviation compas n’est pas une déclinaison : il faudrait une correction supplémentaire pour demander un cap compas.

Établir une ligne par branche : coordonnées → trajet → distance → route vraie → vent/cap vrai/GS → cap magnétique → temps. Somme des temps en minutes, puis ajout à UTC avec la date. En vol, remplacer le temps prévu des branches terminées par le temps réel ; recalculer seulement les branches restantes avec leurs nouveaux vents. Une heure civile d’ouverture nécessite le décalage UTC applicable à la date ; la longitude ne le fournit pas.

**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. La matière 061 comporte 55 questions en 135 minutes dans le tableau EASA cité. Ce chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.

## Références

- [EASA — recueil Aircrew / Part-FCL](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no)
- [EASA — format de la matière, AMC1 ARA.FCL.300(b)](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [FAA PHAK — navigation](https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation)
- [NOAA — Mercator et loxodromie](https://www.nauticalcharts.noaa.gov/learn/nautical-cartography.html)
- [FAA PHAK, chapitre 16 — triangle des vitesses](https://www.faa.gov/sites/faa.gov/files/18_phak_ch16.pdf)

**Support de révision ATPL(A).** À faire valider par votre instructeur. Pour un vol réel, utiliser le manuel de l’avion et les publications en vigueur. Les exemples chiffrés sont pédagogiques.', '**Objective:** The learner can turn a coordinate dossier into distances, calculate headings and groundspeeds with wind, revise a UTC arrival and state the model limitations.

## Read coordinates

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)

Latitude measures angle north or south of the equator; longitude measures angle east or west of the prime meridian. In the exercise’s spherical model, one minute of latitude is approximately 1 NM; one degree is 60 NM. Two points on the same meridian separated by 2°30′ latitude are approximately 150 NM apart. Do not directly apply this rule to longitude differences away from the equator.

### Read before calculating
Convert degrees/minutes using degrees + minutes/60, or work entirely in arcminutes. Minutes are not hundredths of a degree. Identify hemispheres and the specified path: at constant longitude, increasing north latitude means a true track towards north. Coordinates establish points, not duration or an authorised route. Chapter distances use a training sphere; operational routing needs appropriate data and constraints.

## Distance along a parallel

Along a parallel at latitude φ, distance ≈ 60 × longitude difference in degrees × cos φ, in NM. At latitude 60°, cos φ = 0.5: 4° longitude represents 120 NM along the parallel. This generally differs from great-circle distance between the points. Check the 180° meridian crossing: between 179°E and 179°W, the smaller difference is 2°, not 358°.

### Why the cosine?
A latitude circle has radius R cos φ, so its circumference and the length of one degree of longitude shrink with cos φ. Latitude stays constant on that leg. Do not use this formula alone for points at different latitudes or substitute a parallel for a great circle. In a multi-leg dossier, calculate each distance using its geometry and then its own groundspeed. Keep decimals until the final time rounding.

## Great circle and rhumb line

On a sphere, the minor great-circle arc gives the shortest distance between two non-antipodal points. A rhumb line crosses meridians at a constant angle: its true course is constant. On a Mercator chart it appears straight, while a great circle generally curves. Meridians and the equator are special great-circle cases. True course generally changes along a great-circle route.

### Geometry and flying the route
A rhumb line fixes true ground track, not aircraft heading: changing wind requires heading adjustments to stay on track. Along a great circle, even unchanged wind must be resolved against the changing local track. A straight line on Mercator proves neither minimum distance nor minimum time. A required intermediate fix cannot be removed on shortest-distance grounds; coordinates alone establish neither clearance nor obstacle freedom.

## Heading and time conventions

In these exercises, magnetic course = true course − east variation, or + west variation; normalise between 000° and 359°. Calculate true heading using wind in the true reference, then convert that heading to magnetic; distinguish heading from ground track. For UTC, retain the date across midnight: 23:40 + 1 h 35 = 01:15 next day. Earth’s rotation of 15° per hour gives a solar-time difference, not automatically the civil time zone, which follows administrative choices.

### Build the wind triangle, then the navigation log
Ground velocity is air velocity plus wind. Wind is named for where it comes **from**: north wind moves air south. Exercise wind directions and tracks are true, with constant TAS and wind on each leg. Point the nose into wind to cancel cross-track motion.

Resolve components along the track: let Wcross be wind **towards the right** (signed) and Walong wind along track (positive tailwind, negative headwind). With δ = true heading − true track, TAS sin δ = −Wcross. For the forward-flight solution, GS = TAS cos δ + Walong. This solution requires |Wcross|<TAS and GS>0. For pure crosswind of magnitude W, |δ|=arcsin(W/TAS), GS=√(TAS²−W²); for aligned wind, δ=0 and GS=TAS±W. Do not subtract the whole crosswind from TAS. Use degree mode on the calculator.

**Independent guided example:** 84 NM westbound leg, TAS 160 kt, wind from 000° true at 32 kt, variation 5° east. Wind pushes south, so the nose must point north of west. δ=+arcsin(32/160)=+11.54°; true heading 281.54°, magnetic heading 276.54°. GS=√(160²−32²)=156.77 kt; time=60×84/156.77=32.15 min. Vector check: the 32 kt northward air component cancels wind; the remaining component points west. Compass deviation is not variation: a compass heading would need a further correction.

Use a row per leg: coordinates → path → distance → true track → wind/true heading/GS → magnetic heading → time. Add times in minutes, then add to UTC with its date. In flight, replace planned times for completed legs with actual times; recalculate only remaining legs with their new winds. A civil opening time needs the UTC offset applicable on the date; longitude does not provide it.

**Practice format:** 15 chapter MCQs, four choices and one correct answer. Subject 061 has 55 questions in 135 minutes in the cited EASA table. This chapter covers only part of the subject and is not a full paper. EASA framework, including with English or US/British units.

## References

- [Reference 1](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no)
- [Reference 2](https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67)
- [Reference 3](https://www.faa.gov/regulationspolicies/handbooksmanuals/aviation/phak/chapter-16-navigation)
- [Reference 4](https://www.nauticalcharts.noaa.gov/learn/nautical-cartography.html)
- [Reference 5](https://www.faa.gov/sites/faa.gov/files/18_phak_ch16.pdf)

**ATPL(A) revision material.** To be reviewed by your instructor. For an actual flight, use the aircraft manual and current publications. Numerical examples are for training.', 3, 1, 1, 35, '["ATPL", "mcq-four-options"]', '["L’élève peut transformer un dossier de coordonnées en distances, calculer caps et vitesses sol avec le vent, réviser une arrivée UTC et préciser les limites du modèle."]')
ON CONFLICT (id) DO UPDATE SET license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, title_fr = EXCLUDED.title_fr, title_en = EXCLUDED.title_en, content_fr = EXCLUDED.content_fr, content_en = EXCLUDED.content_en, difficulty = EXCLUDED.difficulty, order_index = EXCLUDED.order_index, level = EXCLUDED.level, duration_minutes = EXCLUDED.duration_minutes, tags = EXCLUDED.tags, learning_objectives = EXCLUDED.learning_objectives;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc663d9-0000-4000-8000-00002bc663d9', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Lire les coordonnées', 3, 3, 'Annexe : lire A et B. Quelle distance et quelle direction vraie décrit la branche méridienne AB dans le modèle sphérique ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'Annex: read A and B. What distance and true direction describe meridian leg AB in the spherical model?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["50 NM vers le nord", "90 NM vers le nord", "54 NM vers le nord", "60 NM vers le nord"]', '["50 NM northbound", "90 NM northbound", "54 NM northbound", "60 NM northbound"]', '50 NM vers le nord', '52°00′−51°10′=0°50′, donc 50 NM. La longitude est identique et la latitude nord augmente. 90 soustrait 5200−5110 comme des minutes ; 54 lit 51°10′ comme 51,10° ; 60 ignore les dix minutes initiales. Le temps exige ensuite la vitesse sol.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', '52°00′−51°10′=0°50′, hence 50 NM. Longitude is unchanged and north latitude increases. 90 subtracts 5200−5110 as minutes; 54 reads 51°10′ as 51.10°; 60 ignores the initial ten minutes. Time then needs groundspeed.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc663da-0000-4000-8000-00002bc663da', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Lire les coordonnées', 3, 3, 'Dans le modèle sphérique du cours, une minute d’arc de latitude représente approximativement quelle distance ?', 'In the course’s spherical model, approximately what distance does one arcminute of latitude represent?', '["60 NM", "1/60 NM", "1 km", "1 NM"]', '["60 NM", "1/60 NM", "1 km", "1 NM"]', '1 NM', 'Une minute de latitude représente environ 1 NM dans ce modèle. 60 NM correspond à un degré ; 1/60 NM divise une seconde fois par 60 et correspond à une seconde d’arc du modèle ; 1 km confond mille nautique et kilomètre. Cette règle ne s’étend pas directement aux minutes de longitude hors équateur.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'One latitude minute represents about 1 NM in this model. 60 NM is a degree; 1/60 NM divides by 60 again and corresponds to one arcsecond in the model; 1 km confuses nautical miles and kilometres. This rule does not directly apply to longitude minutes away from the equator.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc6679c-0000-4000-8000-00002bc6679c', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Distance sur un parallèle', 3, 3, 'Annexe : BC suit le parallèle indiqué. Utiliser le cosinus fourni. Quelle distance à 0,1 NM près ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'Annex: BC follows the stated parallel. Use the supplied cosine. What distance to 0.1 NM?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["341,1 NM", "136,7 NM", "129,3 NM", "210,0 NM"]', '["341.1 NM", "136.7 NM", "129.3 NM", "210.0 NM"]', '129,3 NM', 'À l’ouest, 008°20′ à 004°50′ donne 3°30′=3,5°. d=60×3,5×0,6157=129,297 NM. 210 omet cos φ ; 341,1 divise par cos φ ; 136,7 traite les minutes comme centièmes (8,20−4,50=3,70). Ce résultat concerne le parallèle imposé, pas une orthodromie libre.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'West longitudes 008°20′ to 004°50′ differ by 3°30′=3.5°. d=60×3.5×0.6157=129.297 NM. 210 omits cos φ; 341.1 divides by cos φ; 136.7 treats minutes as hundredths (8.20−4.50=3.70). This is for the specified parallel, not an unrestricted great circle.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc6679d-0000-4000-8000-00002bc6679d', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Distance sur un parallèle', 3, 3, 'Annexe, vent initial : après calcul de la distance BC, quelle durée sur BC à 0,1 min près ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'Annex, initial wind: after calculating BC distance, what BC duration to 0.1 min?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["66,3 min", "40,8 min", "45,6 min", "51,7 min"]', '["66.3 min", "40.8 min", "45.6 min", "51.7 min"]', '40,8 min', 'BC va vers l’est ; le vent du 270° est arrière : GS=170+20=190 kt. Distance 129,297 NM, donc 60×129,297/190=40,831 min. 45,6 utilise TAS ; 51,7 inverse le vent (150 kt) ; 66,3 utilise 210 NM sans cosinus. Conserver les décimales pour l’horaire total.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'BC goes east; wind from 270° is a tailwind: GS=170+20=190 kt. Distance 129.297 NM, so 60×129.297/190=40.831 min. 45.6 uses TAS; 51.7 reverses wind (150 kt); 66.3 uses 210 NM without the cosine. Retain decimals for total timing.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc6679e-0000-4000-8000-00002bc6679e', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Distance sur un parallèle', 3, 3, 'Autre dossier : deux points à 48°N, longitudes 175°40′E et 177°50′W. Parcours court le long du parallèle par le méridien 180° ; cos48°=0,6691. Distance au NM près ?', 'Separate dossier: two points at 48°N, longitudes 175°40′E and 177°50′W. Short path along the parallel across 180°; cos48°=0.6691. Distance to the nearest NM?', '["261 NM", "87 NM", "390 NM", "285 NM"]', '["261 NM", "87 NM", "390 NM", "285 NM"]', '261 NM', 'Écart court : 4°20′ jusqu’à 180°, puis 2°10′, soit 6°30′=6,5°. Distance=60×6,5×0,6691=260,949 NM. 87 soustrait les magnitudes et obtient 2°10′ ; 390 omet cos φ ; 285 obtient à tort 7,10° après calcul décimal 180−175,40+180−177,50. Franchir 180° ne change pas automatiquement la date UTC.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'Short difference: 4°20′ to 180°, then 2°10′, totalling 6°30′=6.5°. Distance=60×6.5×0.6691=260.949 NM. 87 subtracts magnitudes to get 2°10′; 390 omits cos φ; 285 wrongly obtains 7.10° by decimal arithmetic 180−175.40+180−177.50. Crossing 180° does not automatically change the UTC date.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc6679f-0000-4000-8000-00002bc6679f', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Distance sur un parallèle', 3, 3, 'Pour la liaison directe A–C, on propose la formule de distance sur un parallèle. Quelle analyse est correcte ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'For direct A–C, the parallel-distance formula is proposed. Which analysis is correct?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["Deux longitudes Ouest nécessitent leur somme dans la formule", "Le cosinus de latitude n’est utilisable qu’à l’équateur", "Prendre la latitude moyenne suffit pour une distance A–C exacte", "Les latitudes diffèrent : la formule seule ne décrit pas A–C"]', '["Two west longitudes require adding them in the formula", "The latitude cosine can only be used at the equator", "Using mean latitude is enough for an exact A–C distance", "Latitudes differ: this formula alone does not describe A–C"]', 'Les latitudes diffèrent : la formule seule ne décrit pas A–C', 'La formule décrit un arc de latitude constante, alors que A et C n’ont pas la même latitude. Deux longitudes Ouest se soustraient ici ; le cosinus réduit justement la longueur hors équateur ; la latitude moyenne ne rétablit pas la composante nord–sud manquante. Définir et calculer le trajet A–C approprié.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'The formula describes a constant-latitude arc, but A and C have different latitudes. Two west longitudes are subtracted here; the cosine specifically reduces length away from the equator; mean latitude does not restore the missing north–south component. Define and calculate the appropriate A–C path.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc66b61-0000-4000-8000-00002bc66b61', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Orthodromie et loxodromie', 3, 3, 'Le dossier impose un passage par B. Un logiciel propose l’arc mineur A–C, plus court que A–B–C sur la sphère. Quel usage de cette information est justifié ?', 'The dossier requires passage through B. Software proposes the minor A–C arc, shorter than A–B–C on the sphere. What use of this information is justified?', '["Déduire une arrivée plus tôt sans recalculer le vent", "Conserver les temps AB–BC pour le nouveau trajet direct", "Comparer la géométrie, puis vérifier toute modification de route", "Remplacer AB–BC puisque la distance calculée est moindre"]', '["Infer earlier arrival without recalculating wind", "Keep AB–BC times for the new direct path", "Compare geometry, then verify any route amendment", "Replace AB–BC because calculated distance is shorter"]', 'Comparer la géométrie, puis vérifier toute modification de route', 'La distance minimale est une propriété géométrique, pas une autorisation de supprimer B. Le changement exige vérification des contraintes et, s’il est retenu, de nouveaux vents et temps. Distance moindre ne suffit pas à prouver temps moindre ; les temps de l’ancienne route ne s’appliquent pas à la nouvelle.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'Minimum distance is a geometric property, not permission to omit B. A change needs constraint checks and, if adopted, new wind and time calculations. Shorter distance alone does not prove shorter time; old-route times do not apply to the new route.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc66b62-0000-4000-8000-00002bc66b62', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Orthodromie et loxodromie', 3, 3, 'Quelle grandeur une loxodromie conserve-t-elle par définition ?', 'Which quantity does a rhumb line maintain by definition?', '["Le rapport constant entre TAS et vitesse sol", "L’angle de la route vraie avec les méridiens", "Le cap vrai de l’avion malgré un vent changeant", "L’angle de la route avec les méridiens magnétiques"]', '["A constant ratio of TAS to groundspeed", "True-track angle to the meridians", "Aircraft true heading despite changing wind", "Track angle to magnetic meridians"]', 'L’angle de la route vraie avec les méridiens', 'La définition porte sur la direction du trajet par rapport au nord vrai local. Le cap dépend du vent ; la référence magnétique dépend de la déclinaison ; TAS/GS dépend du triangle des vitesses. Aucun de ces trois éléments n’est fixé par la géométrie loxodromique.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'The definition concerns path direction relative to local true north. Heading depends on wind; magnetic reference depends on variation; TAS/GS depends on the wind triangle. Rhumb-line geometry fixes none of those three quantities.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc66b63-0000-4000-8000-00002bc66b63', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Orthodromie et loxodromie', 3, 3, 'BC est dessiné comme un segment horizontal sur une carte Mercator, à la latitude de l’annexe. Quelle interprétation convient au trajet vers C ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'BC is drawn as a horizontal segment on a Mercator chart at the annex latitude. Which interpretation fits travel towards C?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["Parallèle, route vraie 090°, loxodromie", "Grand cercle, route vraie 090°, orthodromie", "Parallèle, route magnétique 090°, loxodromie", "Parallèle, route vraie 270°, loxodromie"]', '["Parallel, true track 090°, rhumb line", "Great circle, true track 090°, great-circle route", "Parallel, magnetic track 090°, rhumb line", "Parallel, true track 270°, rhumb line"]', 'Parallèle, route vraie 090°, loxodromie', 'Le parallèle non équatorial est une loxodromie, pas un grand cercle. Les longitudes Ouest diminuent vers C : on va vers l’est, route vraie 090° et non 270°. La route magnétique serait 096° avec la déclinaison donnée ; ce n’est pas le cap si le vent comporte du travers.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'The non-equatorial parallel is a rhumb line, not a great circle. West longitudes decrease towards C: travel is eastbound, true track 090° rather than 270°. Magnetic track would be 096° with the supplied variation; this is not heading when wind has a cross-track component.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('2bc66b64-0000-4000-8000-00002bc66b64', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Orthodromie et loxodromie', 3, 3, 'Variante géométrique BC : le logiciel fournit pour l’orthodromie une route vraie initiale 088,6° et finale 091,4°. Même vent vrai du 270°/20 kt. Comment établir caps et temps ?', 'BC geometric variant: software gives initial true track 088.6° and final track 091.4° for the great circle. Same true wind from 270°/20 kt. How should headings and times be established?', '["Garder le cap 090° et la vitesse sol de la branche parallèle", "Moyenner les deux routes puis garder ce cap tout le trajet", "Convertir les routes en magnétique et les utiliser comme caps", "Recomposer le vent sur les routes locales puis sommer les temps"]', '["Keep heading 090° and the parallel leg’s groundspeed", "Average both tracks and hold that heading throughout", "Convert tracks to magnetic and use them as headings", "Resolve wind against local tracks, then sum times"]', 'Recomposer le vent sur les routes locales puis sommer les temps', 'La convergence des méridiens fait varier la route de l’orthodromie ; la composante de vent varie donc relativement à cette route. Garder 090° ou sa moyenne ne suit pas exactement la courbe ; la conversion magnétique n’annule pas la dérive. Les deux angles seuls ne donnent pas un journal complet : utiliser les distances et conditions des tronçons.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'Meridian convergence changes great-circle track, so wind components relative to track change too. Holding 090° or the mean does not follow the curve exactly; magnetic conversion does not cancel drift. Two angles alone do not give a complete log: use segment distances and conditions.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('4d0774b3-0000-4000-8000-00004d0774b3', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Conventions de cap et temps', 3, 3, 'Annexe, AB et vent initial : quel triplet cap vrai / cap magnétique / GS, à 0,1 près ? Annuler la dérive sur la route imposée.

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'Annex, AB with initial wind: which true heading / magnetic heading / GS triplet, to 0.1? Cancel drift on the specified track.

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["353,2° / 347,2° / 168,8 kt", "000,0° / 006,0° / 170,0 kt", "353,2° / 359,2° / 168,8 kt", "006,8° / 012,8° / 168,8 kt"]', '["353.2° / 347.2° / 168.8 kt", "000.0° / 006.0° / 170.0 kt", "353.2° / 359.2° / 168.8 kt", "006.8° / 012.8° / 168.8 kt"]', '353,2° / 359,2° / 168,8 kt', 'AB est au nord. Le vent de l’ouest pousse à droite : viser à gauche, δ=−arcsin(20/170)=−6,756°. Cap vrai 353,244°, puis +6° Ouest donne 359,244° magnétique ; GS=√(170²−20²)=168,819 kt. 006,8° inverse la correction de dérive ; 347,2° inverse le signe de déclinaison ; 000°/170 ignore le travers. Aucun cap compas n’est demandé.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'AB is northbound. West wind pushes right: aim left, δ=−arcsin(20/170)=−6.756°. True heading 353.244°, then +6° west gives magnetic 359.244°; GS=√(170²−20²)=168.819 kt. 006.8° reverses drift correction; 347.2° reverses variation; 000°/170 ignores crosswind. No compass heading is requested.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('4d0774b4-0000-4000-8000-00004d0774b4', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Conventions de cap et temps', 3, 3, 'Annexe : sur BC seulement, le vent devient 360° vrai/30 kt, TAS inchangée. Quel cap magnétique et quelle durée sur BC, à 0,1 près ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'Annex: on BC only, wind becomes 360° true/30 kt, TAS unchanged. What magnetic heading and BC duration, to 0.1?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["096,0° et 45,6 min", "085,8° et 46,4 min", "106,2° et 46,4 min", "073,8° et 46,4 min"]', '["096.0° and 45.6 min", "085.8° and 46.4 min", "106.2° and 46.4 min", "073.8° and 46.4 min"]', '085,8° et 46,4 min', 'Route est 090°. Le vent du nord pousse au sud : cap vrai=90−arcsin(30/170)=79,836° ; cap magnétique=85,836°. GS=√(170²−30²)=167,332 kt ; durée=60×129,297/167,332=46,362 min. 106,2° vise du mauvais côté ; 073,8° soustrait la déclinaison Ouest ; 096°/45,6 ignore le travers et utilise TAS comme GS.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'Track is east, 090°. North wind pushes south: true heading=90−arcsin(30/170)=79.836°; magnetic heading=85.836°. GS=√(170²−30²)=167.332 kt; time=60×129.297/167.332=46.362 min. 106.2° aims to the wrong side; 073.8° subtracts west variation; 096°/45.6 ignores crosswind and uses TAS as GS.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('4d0774b5-0000-4000-8000-00004d0774b5', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Conventions de cap et temps', 3, 3, 'Annexe, vent initial sur les deux branches, passage par B sans délai. Quelle arrivée à C, arrondie à la minute la plus proche après le calcul complet ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'Annex, initial wind on both legs, no delay at B. What arrival at C, rounded to the nearest minute after the complete calculation?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["00:21 UTC le 13 novembre", "00:21 UTC le 12 novembre", "00:25 UTC le 13 novembre", "00:19 UTC le 13 novembre"]', '["00:21 UTC on 13 November", "00:21 UTC on 12 November", "00:25 UTC on 13 November", "00:19 UTC on 13 November"]', '00:21 UTC le 13 novembre', 'AB : 60×50/√(170²−20²)=17,770 min. BC : 60×129,297/190=40,831 min. Total 58,601 min ; 23:22 le 12 +58 min 36 s≈00:20:36 le 13, arrondi 00:21. Le 12 oublie le changement de date ; 00:25 utilise TAS sur les deux branches ; 00:19 ajoute le vent comme arrière sur AB aussi. N’arrondir qu’à la fin.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'AB: 60×50/√(170²−20²)=17.770 min. BC: 60×129.297/190=40.831 min. Total 58.601 min; 23:22 on the 12th +58 min 36 s≈00:20:36 on the 13th, rounded 00:21. The 12th omits date rollover; 00:25 uses TAS on both legs; 00:19 adds tailwind on AB too. Round only at the end.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('4d0774b6-0000-4000-8000-00004d0774b6', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Conventions de cap et temps', 3, 3, 'Révision du dossier : AB a réellement pris 24 min ; sur BC, vent maintenant 360° vrai/30 kt, TAS 170 kt. Aucun délai à B. Nouvelle arrivée à C, à la minute la plus proche ?

![Dossier](/illustrations/atpl-061-001-route-log.svg)', 'Dossier revision: AB actually took 24 min; on BC, wind is now 360° true/30 kt, TAS 170 kt. No delay at B. Revised arrival at C, to the nearest minute?

![Dossier](/illustrations/en/atpl-061-001-route-log.svg)', '["00:27 UTC le 13 novembre", "00:26 UTC le 13 novembre", "00:32 UTC le 12 novembre", "00:32 UTC le 13 novembre"]', '["00:27 UTC on 13 November", "00:26 UTC on 13 November", "00:32 UTC on 12 November", "00:32 UTC on 13 November"]', '00:32 UTC le 13 novembre', 'BC : 129,297 NM à √(170²−30²)=167,332 kt, soit 46,362 min. Depuis départ : 24+46,362=70,362 min ; 23:22 le 12 donne 00:32:22 le 13, arrondi 00:32. 00:27 conserve l’ancien vent BC ; 00:26 conserve le temps prévu AB au lieu du réel ; le 12 oublie minuit. Le nouveau vent ne réécrit pas le temps déjà observé.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'BC: 129.297 NM at √(170²−30²)=167.332 kt, taking 46.362 min. Since departure: 24+46.362=70.362 min; 23:22 on the 12th gives 00:32:22 on the 13th, rounded 00:32. 00:27 retains old BC wind; 00:26 uses planned AB time instead of actual; the 12th omits midnight. New wind does not rewrite observed elapsed time.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

INSERT INTO questions (id, lesson_id, license, category, theme, subtopic, difficulty, level, question_fr, question_en, options, options_en, answer_key, explanation_fr, explanation_en, tags) VALUES
('4d0774b7-0000-4000-8000-00004d0774b7', '18a1be56-0000-4000-8000-000018a1be56', 'ATPL', 'navigation', 'navigation', 'Conventions de cap et temps', 3, 3, 'Arrivée à C : 00:32 UTC le 13 novembre. Ouverture : 01:00 heure civile locale, sans décalage UTC ni date locale d’ouverture. Quelle méthode permet de comparer ces horaires ?', 'Arrival at C: 00:32 UTC on 13 November. Opening: 01:00 local civil time, without UTC offset or local opening date. Which method allows these times to be compared?', '["Comparer directement 00:32 et 01:00 sur le même cadran", "Reprendre le décalage d’un vol estival sans vérifier la date", "Obtenir le décalage applicable et la date locale d’ouverture", "Appliquer les 19 min 20 s Ouest issus de la longitude"]', '["Compare 00:32 and 01:00 directly on the same clock", "Reuse a summer flight’s offset without checking the date", "Obtain the applicable offset and local opening date", "Apply 19 min 20 s west derived from longitude"]', 'Obtenir le décalage applicable et la date locale d’ouverture', 'Il faut exprimer arrivée et ouverture sur la même référence datée. Les 4°50′ Ouest donnent 19 min 20 s de temps solaire moyen, pas le fuseau civil. Comparer les cadrans ignore le décalage ; réutiliser l’été suppose une règle saisonnière non fournie. Sans le décalage applicable et la date, aucune conclusion avant/après ouverture n’est établie.

![ATPL_061_001](/illustrations/atpl-061-001.svg)', 'Arrival and opening need the same dated time reference. 4°50′ west gives 19 min 20 s of mean solar time, not a civil time zone. Comparing clock readings ignores the offset; reusing summer assumes an unsupplied seasonal rule. Without the applicable offset and date, arrival before or after opening is not established.

![ATPL_061_001](/illustrations/en/atpl-061-001.svg)', '["ATPL", "exam-mcq", "exam-subject:061"]')
ON CONFLICT (id) DO UPDATE SET lesson_id = EXCLUDED.lesson_id, license = EXCLUDED.license, category = EXCLUDED.category, theme = EXCLUDED.theme, subtopic = EXCLUDED.subtopic, difficulty = EXCLUDED.difficulty, level = EXCLUDED.level, question_fr = EXCLUDED.question_fr, question_en = EXCLUDED.question_en, options = EXCLUDED.options, options_en = EXCLUDED.options_en, answer_key = EXCLUDED.answer_key, explanation_fr = EXCLUDED.explanation_fr, explanation_en = EXCLUDED.explanation_en, tags = EXCLUDED.tags;

COMMIT;
