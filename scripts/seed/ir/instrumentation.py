"""IR 022: pressure references, setting errors and static-system diagnosis."""
from shared.authoring import author


def build():
    author('IR','instrumentation','022','Altimétrie et circuit statique','Altimetry and the static system',[
      ('Choisir la référence','Select the reference',
       '''### Identifier la grandeur avant de calculer

L’altimètre transforme une pression statique en indication selon une loi d’atmosphère et un calage. Il ne mesure pas directement la distance au sol. Distinguer trois références :

- **QNH :** altitude AMSL approximative, sans suppression des erreurs instrumentales ou de température.
- **QFE :** hauteur au-dessus du repère de l’aérodrome, pas au-dessus du sol survolé à cet instant.
- **1013,25 hPa :** altitude-pression servant aux niveaux de vol. Un même niveau ne correspond pas partout à une altitude vraie constante.

**Exemple résolu.** L’aérodrome est à 450 ft AMSL et l’avion vole 1 200 ft au-dessus de son repère. Sans erreur d’altimètre, on lit 1 200 ft au QFE et 450 + 1 200 = **1 650 ft** au QNH. Au-dessus d’un relief voisin à 1 400 ft AMSL, il ne resterait que 250 ft. L’indication au QNH ne donne donc pas à elle seule la hauteur au-dessus du relief.

**Vérifier sa compréhension.** Au QFE de cet aérodrome, que représente l’indication au-dessus d’une vallée ? Toujours la hauteur par rapport au repère QFE, pas au fond de vallée. Employer les transitions et calages publiés pour le vol concerné.''',
       '''### Identify the quantity before calculating

An altimeter converts static pressure into an indication using an atmospheric model and a setting. It does not directly measure distance above ground. Distinguish three references:

- **QNH:** approximate AMSL altitude, without eliminating instrument or temperature errors.
- **QFE:** height above the aerodrome datum, not above the ground immediately below.
- **1013.25 hPa:** pressure altitude used for flight levels. A given level does not represent a constant true altitude everywhere.

**Worked example.** The aerodrome is at 450 ft AMSL and the aircraft is flying 1,200 ft above its datum. With no altimeter error, you read 1,200 ft on QFE and 450 + 1,200 = **1,650 ft** on QNH. Above nearby terrain at 1,400 ft AMSL, only 250 ft would remain. The QNH indication alone therefore does not give the height above terrain.

**Check understanding.** Using that aerodrome’s QFE above a valley, what does the indication represent? Height above the QFE datum, not the valley floor. Use the transition and setting procedures published for the flight.'''),
      ('Quantifier une erreur de calage','Quantify a setting error',
       '''### Calculer, puis contrôler le signe

À pression statique constante, augmenter le calage augmente l’indication. Près du niveau de la mer, 1 hPa vaut environ **27 ft**, et davantage en altitude. Pour l’examen, les objectifs d’apprentissage 050 retiennent 30 ft par hPa jusqu’à 700 hPa : utilisez toujours la valeur donnée par l’énoncé, et 30 s’il n’en donne pas.

1. Écart de calage = calage affiché − QNH correct.
2. Erreur d’indication = écart signé × 27.
3. Indication au bon QNH = indication initiale − erreur.

**Exemple résolu.** En descente, l’altimètre est resté sur 1013 hPa alors que le QNH est 998 hPa ; il indique 4 500 ft. Écart : +15 hPa ; erreur : +405 ft ; indication au bon QNH : 4 500 − 405 = **4 095 ft**. Ce résultat n’est pas encore une altitude vraie corrigée de la température.

**Contrôle inverse.** À position inchangée, passer de 998 à 1013 hPa ferait monter l’indication. Avec un calage trop élevé, on retranche donc 405 ft ; les ajouter aggraverait l’erreur.

**Application autonome.** QNH correct 1008 hPa, calage 1000 hPa, indication 2 400 ft. Avant de lire la solution, prévoir si le bon calage donnera plus ou moins. Solution : écart −8 hPa, erreur −216 ft, indication corrigée **2 616 ft**.''',
       '''### Calculate, then check the sign

At constant static pressure, increasing the setting increases the indication. Near sea level, 1 hPa is worth about **27 ft**, and more at altitude. For the exam, learning objectives 050 use 30 ft per hPa up to 700 hPa: always use the value given in the question, and 30 if none is given.

1. Setting difference = selected setting minus correct QNH.
2. Indication error = signed difference × 27.
3. Correct-QNH indication = original indication minus error.

**Worked example.** In the descent, the altimeter was left on 1013 hPa although the QNH is 998 hPa; it indicates 4,500 ft. Difference: +15 hPa; error: +405 ft; correct-QNH indication: 4,500 − 405 = **4,095 ft**. This is not yet a temperature-corrected true altitude.

**Reverse check.** At an unchanged position, going from 998 to 1013 hPa would raise the indication. With a setting that is too high, you therefore subtract 405 ft; adding them would worsen the error.

**Independent application.** Correct QNH 1008 hPa, setting 1000 hPa, indication 2,400 ft. Before reading the solution, predict whether the correct setting gives more or less. Solution: difference −8 hPa, error −216 ft, corrected indication **2,616 ft**.'''),
      ('Pression et température réelles','Actual pressure and temperature',
       '''### Séparer deux causes d’erreur

Une variation de pression et une température différente du modèle sont deux problèmes distincts. Vers une pression plus basse sans recalage, l’indication peut surestimer l’altitude. Avec un QNH correct mais de l’air plus froid que le modèle, les surfaces de pression sont plus rapprochées : au-dessus du repère, l’altitude vraie peut aussi être inférieure à l’indiquée.

**Méthode.** Vérifier successivement le QNH pertinent, le repère de l’indication et la nécessité d’une correction de température selon la procédure applicable. Un bon QNH ne répond qu’à la première question.

**Situation.** Le QNH a été confirmé, mais une correction de basse température est requise sur une altitude publiée. Modifier le QNH fausserait toutes les indications. Appliquez la méthode publiée aux altitudes concernées et prévenez le contrôle quand elle le demande. Pour les calculs d’examen, l’altitude vraie change d’environ 4 % de la hauteur au-dessus de la station par tranche de 10 °C d’écart avec l’atmosphère standard : 3 000 ft au-dessus d’une station, avec ISA − 20 °C, l’avion est environ 240 ft plus bas qu’indiqué.

**Erreur à éviter.** Les 4 095 ft de l’exemple précédent ne sont pas une marge au-dessus des obstacles : ce calcul corrige le calage, mais ni la température, ni le relief, ni la marge réglementaire.''',
       '''### Separate two causes of error

A pressure change and a temperature departure from the model are different problems. Moving towards lower pressure without resetting may cause altitude overreading. With correct QNH but air colder than the model, pressure surfaces are closer together: above the datum, true altitude may also be below indicated altitude.

**Method.** Check the relevant QNH, the indication’s datum, and whether the applicable procedure requires a temperature correction. Correct QNH answers only the first question.

**Scenario.** QNH has been confirmed, but a published altitude requires cold-temperature correction. Changing the QNH would falsify every indication. Apply the published method to the altitudes concerned and tell ATC when it requires you to. For exam calculations, true altitude changes by about 4% of the height above the station for each 10 °C of deviation from standard: 3,000 ft above a station, at ISA − 20 °C, the aircraft is about 240 ft lower than indicated.

**Avoid this mistake.** The 4,095 ft of the preceding example is not obstacle clearance: this calculation corrects the setting, but not temperature, terrain or the regulatory margin.'''),
      ('Identifier une obstruction statique','Identify static blockage',
       '''### Raisonner à partir des pressions

Prenons une prise statique complètement bouchée et un Pitot libre : la pression du moment du blocage reste piégée dans le circuit. L’anémomètre compare la pression totale présente à la statique piégée. Comparer l’altitude actuelle à **l’altitude du blocage**, pas seulement constater une montée ou une descente. On suppose que la pression extérieure ne change qu’avec l’altitude.

- **Au-dessus du blocage :** statique piégée trop élevée, différence de pression trop faible, sous-indication de vitesse par rapport à une statique correcte.
- **Au-dessous :** statique piégée trop faible, différence trop grande, surindication.
- **À la même altitude, pression extérieure inchangée :** pas d’erreur due à ce seul écart.

L’altimètre reste à l’indication du blocage si son calage est inchangé. Le variomètre revient vers zéro après son transitoire. Les trois instruments peuvent partager la même panne : trois indications ne sont pas nécessairement trois sources indépendantes.

**Contre-exemple.** Blocage à 3 000 ft, montée à 8 000 ft puis descente à 4 500 ft. Malgré la descente, l’anémomètre **sous-indique encore** : l’avion reste au-dessus de l’altitude du blocage. À 2 000 ft, il surindiquerait.

**Diagnostic.** Recouper avec les sources indépendantes disponibles et appliquer la procédure de l’avion. Une statique de secours peut avoir ses propres corrections. Le radioaltimètre mesure la hauteur au-dessus du sol survolé, en général jusqu’à 2 500 ft ; il ne remplace pas l’altitude barométrique publiée. Ce chapitre enseigne un raisonnement, pas une procédure d’urgence universelle.''',
       '''### Reason from the pressures

Take a completely blocked static port and an open pitot: the pressure present when the blockage occurred stays trapped in the system. The ASI compares current total pressure with trapped static pressure. Compare current altitude with **blockage altitude**, rather than just noting climb or descent. Assume that outside pressure changes only with altitude.

- **Above blockage altitude:** trapped static pressure too high, measured difference too small, airspeed underreading compared with correct static pressure.
- **Below:** trapped static pressure too low, difference too large, overreading.
- **Same altitude, unchanged outside pressure:** no error from this difference alone.

The altimeter stays at the blockage indication if its setting is unchanged. The VSI returns towards zero after its transient. All three may share the same fault: three indications do not necessarily represent three independent sources.

**Counterexample.** Blockage at 3,000 ft, climb to 8,000 ft, then descent to 4,500 ft. Despite descending, the ASI **still underreads**: the aircraft remains above blockage altitude. At 2,000 ft it would overread.

**Diagnosis.** Cross-check available independent sources and follow the aircraft procedure. An alternate static source may require its own corrections. The radio altimeter measures height above the ground below, generally up to 2,500 ft; it does not replace published barometric altitude. This chapter teaches reasoning, not a universal emergency procedure.''')],
'''2|Au parking, vous passez le calage altimétrique de 1000 à 1010 hPa. Avec 27 ft par hPa, comment change l’indication de l’altimètre ?|On the parking stand, you change the altimeter setting from 1000 to 1010 hPa. At 27 ft per hPa, how does the altimeter indication change?|+270 ft~−270 ft~+27 ft~−27 ft|+270 ft~−270 ft~+27 ft~−27 ft|10 × 27 = 270 ft. Augmenter le calage augmente l’indication ; −270 inverse le sens et 27 oublie le facteur 10.|10 × 27 = 270 ft. Raising the setting raises the indication; −270 reverses the sign and 27 misses the factor of 10.
1|L’aérodrome est à 600 ft AMSL et vous volez 900 ft au-dessus de lui. Sans erreur d’altimètre, que lisez-vous au QNH, puis au QFE ?|The aerodrome is at 600 ft AMSL and you are flying 900 ft above it. With no altimeter error, what do you read on QNH, then on QFE?|1 500 ft / 900 ft~900 ft / 1 500 ft~900 ft / 300 ft~1 500 ft / 600 ft|1,500 ft / 900 ft~900 ft / 1,500 ft~900 ft / 300 ft~1,500 ft / 600 ft|QNH : 600 + 900 = 1 500 ft AMSL ; QFE : 900 ft au-dessus du repère. Inverser les deux confond altitude et hauteur.|QNH: 600 + 900 = 1,500 ft AMSL; QFE: 900 ft above the datum. Swapping them confuses altitude and height.
1|Au calage standard, FL 70 représente…|At standard setting, FL 70 represents…|7 000 ft d’altitude-pression à 1013,25 hPa~7 000 ft au-dessus du sol survolé~Toujours 7 000 ft d’altitude vraie AMSL~7 000 ft au-dessus du repère QFE|7,000 ft pressure altitude at 1013.25 hPa~7,000 ft above the ground below~Always 7,000 ft true AMSL altitude~7,000 ft above the QFE datum|Le niveau utilise la référence standard, pas une hauteur au-dessus du sol ni une altitude vraie constante.|A flight level uses the standard reference, not height above the ground or constant true altitude.
1|Au QFE d’un aérodrome, l’avion survole une vallée plus basse. À quoi l’indication se rapporte-t-elle ?|Using an aerodrome QFE, the aircraft crosses a lower valley. What is the indication referenced to?|Au repère de ce QFE~Au terrain sous l’avion~Au niveau moyen de la mer~À la référence 1013,25 hPa|That QFE datum~Terrain below the aircraft~Mean sea level~The 1013.25 hPa reference|Le repère QFE ne se déplace pas avec le relief. L’altimètre n’indique donc pas la hauteur au-dessus de la vallée.|The QFE datum does not move with terrain. The altimeter therefore does not show the height above the valley.
2|Le QNH est 1000 hPa, mais votre altimètre est calé sur 1010 hPa. Avec 27 ft par hPa, son indication est…|The QNH is 1000 hPa, but your altimeter is set to 1010 hPa. At 27 ft per hPa, its indication is…|Environ 270 ft trop haute~Environ 270 ft trop basse~Environ 27 ft trop haute~Environ 27 ft trop basse|About 270 ft too high~About 270 ft too low~About 27 ft too high~About 27 ft too low|Écart : 1010 − 1000 = +10 hPa. Le calage trop élevé produit une surestimation de 270 ft ; 27 ft ne correspond qu’à 1 hPa.|Difference: 1010 − 1000 = +10 hPa. The excessive setting produces 270 ft overreading; 27 ft corresponds to only 1 hPa.
2|Votre altimètre indique 3 000 ft avec un calage trop élevé, qui ajoute 270 ft à l’indication. Que lirez-vous après avoir affiché le bon QNH ?|Your altimeter indicates 3,000 ft with a setting that is too high, which adds 270 ft to the indication. What will you read after setting the correct QNH?|2 730 ft~3 270 ft~2 970 ft~3 000 ft|2,730 ft~3,270 ft~2,970 ft~3,000 ft|Retrancher la surestimation : 3 000 − 270 = 2 730 ft. Ajouter 270 aggrave l’erreur ; cela ne corrige pas la température.|Subtract the overreading: 3,000 − 270 = 2,730 ft. Adding 270 worsens the error; this does not correct temperature.
3|Vous volez à altitude indiquée constante vers une zone de basse pression, sans changer le calage. Qu’arrive-t-il à l’avion ?|You fly at a constant indicated altitude towards an area of low pressure, without changing the setting. What happens to the aircraft?|Son altitude vraie diminue sans que l’altimètre le montre~Son altitude vraie augmente sans que l’altimètre le montre~Sa hauteur au-dessus du sol reste constante~Rien : l’altimètre compense la baisse de pression|Its true altitude decreases without the altimeter showing it~Its true altitude increases without the altimeter showing it~Its height above the ground stays constant~Nothing: the altimeter compensates for the pressure drop|Le QNH local baisse : le calage affiché devient trop élevé et l’altimètre surestime l’altitude. En gardant la même indication, l’avion descend donc réellement, et sa marge au-dessus du relief diminue. L’altimètre ne compense rien tant que le calage n’est pas changé.|The local QNH falls: the setting becomes too high and the altimeter overreads. By keeping the same indication, the aircraft is therefore actually descending, and its margin above terrain shrinks. The altimeter compensates for nothing until the setting is changed.
3|En approche, le QNH affiché est correct, mais l’air est beaucoup plus froid que l’atmosphère standard. Quelle est la conséquence ?|On approach, the QNH set is correct, but the air is much colder than the standard atmosphere. What is the consequence?|L’altitude vraie est inférieure à l’altitude indiquée~Aucune : un QNH correct compense aussi la température~L’altitude vraie est supérieure à l’altitude indiquée~Le QNH se comporte alors comme un QFE|True altitude is below indicated altitude~None: a correct QNH also compensates for temperature~True altitude is above indicated altitude~The QNH then behaves like a QFE|Dans l’air froid, les surfaces de pression sont plus rapprochées : au-dessus de la station, l’avion est plus bas que l’altimètre ne l’indique. Le QNH correct ne compense pas cet effet et reste une référence AMSL ; d’où la correction de température sur les altitudes publiées. Ordre de grandeur (règle des 4 %) : 4 % de la hauteur au-dessus de la station par tranche de 10 °C d’écart avec l’atmosphère standard.|In cold air, pressure surfaces are closer together: above the station, the aircraft is lower than the altimeter indicates. A correct QNH does not compensate for this and remains an AMSL reference; hence the temperature correction on published altitudes. Order of magnitude (4% rule): 4% of the height above the station for each 10 °C of deviation from standard.
3|Une procédure d’approche demande une correction de basse température. Comment l’appliquez-vous ?|An approach procedure requires a cold-temperature correction. How do you apply it?|Avec la méthode publiée, sur les altitudes concernées~En modifiant le calage QNH pour toute l’approche~En ajoutant 27 ft par degré Celsius~En remplaçant les altitudes par des hauteurs au radioaltimètre|With the published method, on the altitudes concerned~By changing the QNH setting for the whole approach~By adding 27 ft per degree Celsius~By replacing the altitudes with radio altimeter heights|On corrige les altitudes publiées concernées avec la méthode prévue, sans toucher au QNH. Modifier le calage fausserait toutes les indications ; 27 ft est la valeur d’un hectopascal, pas d’un degré ; le radioaltimètre mesure une hauteur au-dessus du sol, pas une altitude.|Correct the published altitudes concerned with the prescribed method, leaving the QNH alone. Changing the setting would falsify every indication; 27 ft is the value of one hectopascal, not one degree; a radio altimeter measures height above the ground, not altitude.
4|En montée, la prise statique se bouche complètement à 5 000 ft. Vous ne touchez pas au calage. Vous passez maintenant 6 000 ft : que montre l’altimètre ?|In the climb, the static port becomes completely blocked at 5,000 ft. You leave the setting unchanged. You are now passing 6,000 ft: what does the altimeter show?|Il reste à l’indication du blocage~Il suit la montée avec un retard constant~Il revient progressivement à zéro~Il affiche l’altitude-pression correcte malgré le blocage|It stays at the blockage indication~It follows the climb with constant lag~It gradually returns to zero~It shows correct pressure altitude despite blockage|La pression appliquée et le calage restent fixes. Une indication figée ne doit pas être confondue avec un décalage qui continuerait à suivre la montée.|Applied pressure and setting remain fixed. A frozen indication is not an offset that continues to follow the climb.
4|La prise statique est complètement bouchée et l’avion continue de monter. Une fois l’aiguille stabilisée, qu’indique le variomètre ?|The static port is completely blocked and the aircraft keeps climbing. Once the needle has settled, what does the vertical speed indicator show?|Zéro~Le taux réel de montée~Le dernier taux de montée indéfiniment~Un taux de descente égal au taux réel de montée|Zero~Actual climb rate~The last climb rate indefinitely~A descent rate equal to actual climb rate|Après égalisation interne, il n’y a plus de variation de pression à mesurer. Ne pas confondre ce comportement avec l’altimètre figé.|After internal equalisation, no pressure change remains to measure. Do not confuse this behaviour with the frozen altimeter.
4|La prise statique se bouche complètement à 5 000 ft ; le Pitot reste libre. L’avion monte à 7 000 ft, puis descend à 6 000 ft, en atmosphère standard. À 6 000 ft, quelle est l’erreur de l’anémomètre ?|The static port becomes completely blocked at 5,000 ft; the pitot remains open. The aircraft climbs to 7,000 ft, then descends to 6,000 ft, in a standard atmosphere. At 6,000 ft, what is the airspeed indicator error?|Sous-indication~Surindication~Aucune, car l’avion descend~Elle ne dépend pas de l’altitude du blocage|Underreading~Overreading~None, because the aircraft is descending~It does not depend on the blockage altitude|6 000 ft reste au-dessus de 5 000 ft : statique piégée trop élevée, différence mesurée trop faible. Le sens de déplacement ne suffit pas à conclure.|6,000 ft remains above 5,000 ft: trapped static too high, measured difference too small. Direction of motion alone cannot determine the error.
4|La prise statique se bouche complètement à 5 000 ft ; le Pitot reste libre. L’avion descend à 4 000 ft, en atmosphère standard. Quelle est alors l’erreur de l’anémomètre ?|The static port becomes completely blocked at 5,000 ft; the pitot remains open. The aircraft descends to 4,000 ft, in a standard atmosphere. What is the airspeed indicator error then?|Surindication~Sous-indication~Aucune, car le Pitot est libre~Vitesse figée à sa valeur du moment du blocage|Overreading~Underreading~None, because the pitot is open~Airspeed frozen at its value when the blockage occurred|Au-dessous du blocage, statique piégée trop faible et différence mesurée trop grande. Un Pitot libre ne corrige pas une référence statique erronée.|Below blockage altitude, trapped static is too low and measured difference too large. An open pitot cannot correct an erroneous static reference.
4|Vous passez sur la prise statique de secours et les indications changent légèrement. Que devez-vous en conclure ?|You select the alternate static source and the indications change slightly. What should you conclude?|C’est normal : le manuel de vol donne les corrections à appliquer~La prise de secours est en panne~Les indications sont maintenant exactes, sans correction~Il faut changer le QNH pour retrouver l’altitude précédente|This is normal: the flight manual gives the corrections to apply~The alternate source has failed~The indications are now exact, with no correction~The QNH must be changed to recover the previous altitude|La pression prise à un autre endroit de l’avion diffère un peu : un léger changement est attendu, et le manuel de vol donne les corrections et la procédure. Il ne prouve ni que la prise de secours est en panne, ni que les indications sont exactes. Le QNH, lui, ne change pas.|Pressure sensed at another place on the aircraft is slightly different: a small change is expected, and the flight manual gives the corrections and the procedure. It proves neither that the alternate source has failed nor that the indications are exact. The QNH itself does not change.
4|Une procédure impose de tenir 3 000 ft AMSL. Pouvez-vous suivre cette altitude au radioaltimètre, s’il fonctionne normalement ?|A procedure requires you to hold 3,000 ft AMSL. Can you fly this altitude by radio altimeter, if it is working normally?|Non, il mesure la hauteur au-dessus du sol survolé~Non, il n’indique rien au-dessous de 2 500 ft~Oui, si le QNH a été confirmé~Oui, en descente stabilisée|No, it measures height above the ground below~No, it shows nothing below 2,500 ft~Yes, if QNH has been confirmed~Yes, in a steady descent|Le radioaltimètre mesure la hauteur au-dessus du sol survolé : si le relief monte, il indique moins alors que l’altitude AMSL n’a pas changé. Un appareil qui marche bien ne mesure donc pas pour autant la bonne grandeur, QNH confirmé ou non. Il indique en général jusqu’à 2 500 ft de hauteur : c’est au-dessous de cette valeur qu’il sert.|The radio altimeter measures height above the ground below: if terrain rises, it reads less although AMSL altitude has not changed. A device that works well therefore does not measure the right quantity, whether QNH is confirmed or not. It generally indicates up to 2,500 ft of height: it is used below that value.''',20,30,
      reference_checked_on='2026-09-27',
      learning_objective='Distinguer altitude et hauteur ; contrôler le signe d’une erreur de calage ; expliquer les effets du froid ; diagnostiquer une statique piégée par rapport à l’altitude du blocage.',
      learning_objective_en='Distinguish altitude from height; check the sign of a setting error; explain cold-air effects; diagnose trapped static pressure relative to blockage altitude.',
      prerequisites=['Pression statique et pression totale', 'Altitude, hauteur et niveau de vol', 'Calcul signé avec un coefficient fourni'],duration_minutes=45,
      extra_sources=[dict(title='FAA PHAK, chapitre 8 — Flight Instruments',url='https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/phak/10_phak_ch8.pdf'),
                     dict(title='FAA AIM 7-2 — erreurs altimétriques ; procédures US hors périmètre',url='https://www.faa.gov/air_traffic/publications/aim_html/chap7_section_2.html')],
      illustration={'src': '/illustrations/ir-022-001.svg',
                    'title': 'Un avion, trois références',
                    'title_en': 'One aeroplane, three references',
                    'subtitle': 'Chaque calage compte depuis son propre zéro ; aucun ne mesure le relief '
                                'survolé.',
                    'subtitle_en': 'Each setting counts from its own zero; none measures the terrain below.',
                    'alt': 'Un avion à 1 650 ft au QNH et 1 200 ft au QFE d’un aérodrome situé à 450 ft ; il '
                           'ne reste que 250 ft au-dessus du relief survolé.',
                    'alt_en': 'An aeroplane at 1,650 ft on QNH and 1,200 ft on the QFE of an aerodrome at 450 '
                              'ft; only 250 ft remain above the hill below.'})
