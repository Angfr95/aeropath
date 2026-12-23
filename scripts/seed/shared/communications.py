"""Shared bilingual radio decisions; common rules remain identical across licences."""
import json
from .authoring import save
from .content import ROOT


def build(program):
    data = {'metadata': {'module_id': 'ATPL_090_001',
                  'program': 'ATPL',
                  'subject': 'communications',
                  'chapter_title': 'Clairances et boucle de collationnement',
                  'chapter_title_en': 'Clearances and the readback loop',
                  'reference_checked_on': '2026-10-01',
                  'learning_objective': 'L’élève peut reconstruire les instructions applicables à son avion, '
                                        'comparer clairance, collationnement et exécution, puis formuler une '
                                        'clarification ou une impossibilité en conservant les limites de '
                                        'l’autorisation.',
                  'learning_objective_en': 'The learner can reconstruct the instructions applicable to their '
                                           'aircraft, compare clearance, readback and execution, then '
                                           'communicate uncertainty or inability while preserving clearance '
                                           'limits.',
                  'estimated_duration_minutes': 45,
                  'difficulty': 'advanced',
                  'prerequisites': ['Distinguer cap, altitude, niveau de vol, vitesse et QNH ; reconnaître '
                                    'indicatif, canal, code SSR et point d’attente piste.'],
                  'exam_subject': '090',
                  'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090',
                  'official_subject_format': {'questions': 34,
                                              'minutes': 60,
                                              'pass_percent': 75,
                                              'source': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                  'sources': [{'title': 'EASA — programme Part-FCL',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8'},
                              {'title': 'EASA — format de la matière, AMC1 ARA.FCL.300(b)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67'},
                              {'title': 'EASA SERA.8015 — clairances et collationnement',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888'},
                              {'title': 'Référence pédagogique vérifiée',
                               'url': 'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'},
                              {'title': 'EASA SERA — procédures vocales, indicatifs et corrections (section 14)',
                               'url': 'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9832'}],
                  'content_status': 'draft',
                  'coverage_status': 'partial',
                  'scope': 'ATPL(A), France / EASA',
                  'quiz_format': 'chapter_practice',
                  'tags': ['ATPL', 'mcq-four-options'],
                  'illustration': {'src': '/illustrations/atpl-090-001.svg',
                                   'title': 'L’écoute ferme la boucle',
                                   'title_en': 'Listening closes the loop',
                                   'subtitle': 'Une valeur mal collationnée se corrige avant d’être suivie.',
                                   'subtitle_en': 'A wrong readback is corrected before it is flown.',
                                   'alt': 'Quatre messages entre la tour et l’avion : maintenez 3 000 ft ; je '
                                          'maintiens 2 000 ft ; négatif, je répète, 3 000 ft ; je maintiens 3 '
                                          '000 ft.',
                                   'alt_en': 'Four messages between the tower and the aircraft: maintain 3,000 '
                                             'ft; maintaining 2,000 ft; negative, I say again, 3,000 ft; '
                                             'maintaining 3,000 ft.'}},
     'concepts': [{'concept_id': 'ATPL_090_001_C01',
                   'title': 'Identifier le destinataire',
                   'title_en': 'Identify the addressee',
                   'content': 'Avant une émission, écouter pour éviter de couper une transmission. Vérifier que '
                              'la clairance concerne son indicatif, particulièrement lorsque deux indicatifs se '
                              'ressemblent. Une transmission partiellement entendue ne doit pas être '
                              'reconstruite à partir de ce que l’on attendait : demander la répétition du '
                              'passage manquant. Employer la phraséologie publiée et une parole claire ; ce '
                              'chapitre travaille la compréhension, sans remplacer un entraînement oral.\n'
                              '\n'
                              '### Tenir un état des instructions\n'
                              'Préparer une grille mentale ou écrite : destinataire, route/cap, niveau, vitesse, '
                              "calage, code et canal. Une instruction ultérieure remplace les éléments qu'elle "
                              "modifie ; ne pas recopier tous les éléments d'un message adressé à un autre "
                              'avion. Une donnée masquée reste inconnue même si elle paraît prévisible.\n'
                              '\n'
                              'Exemple : AER321 a reçu cap 250, 4 000 ft, 170 kt. AER312 reçoit ensuite cap 280. '
                              "Le cap d'AER321 reste 250 : la dernière valeur entendue sur la fréquence n'est "
                              'pas nécessairement sa dernière instruction. Si seul le destinataire est masqué, '
                              "faire lever le doute avant d'attribuer la nouvelle instruction. L'abréviation "
                              "d'un indicatif d'immatriculation peut être initiée par le sol dans les conditions "
                              'des règles de l’air européennes (SERA) ; un indicatif exploitant + numéro de vol '
                              "comme AER321 ne s'abrège pas.",
                   'content_en': 'Listen before transmitting to avoid interrupting another transmission. Check '
                                 'that the clearance addresses your callsign, particularly when similar '
                                 'callsigns share the frequency. Do not reconstruct a partly heard transmission '
                                 'from what you expected: request repetition of the missing part. Use published '
                                 'phraseology and clear speech; this chapter practises comprehension and does '
                                 'not replace oral training.\n'
                                 '\n'
                                 '### Maintain an instruction state\n'
                                 'Use a mental or written grid: addressee, route/heading, level, speed, setting, '
                                 'code and channel. A later instruction replaces the items it amends; do not '
                                 "copy items from another aircraft's message. A blocked item remains unknown "
                                 'even when predictable.\n'
                                 '\n'
                                 'Example: AER321 has heading 250, 4,000 ft and 170 kt. AER312 then receives '
                                 'heading 280. AER321 keeps 250: the latest number heard is not necessarily its '
                                 'latest instruction. If only the addressee is blocked, resolve that uncertainty '
                                 'before assigning the amendment. Ground may initiate a registration '
                                 'abbreviation under the conditions of the European rules of the air (SERA); an '
                                 'operator-plus-flight-number callsign such as AER321 is not abbreviated.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 090',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_090_001_C02',
                   'title': 'Collationner les éléments de sécurité',
                   'title_en': 'Read back safety-related elements',
                   'content': 'Collationner, c’est répéter au contrôleur ce que l’on a reçu, pour qu’il vérifie. '
                              'SERA.8015(e) impose de collationner les clairances de route et tout ce qui touche '
                              'à une piste : y entrer, y atterrir, en décoller, attendre avant, la traverser, y '
                              'circuler ou la remonter. Il faut aussi collationner la piste en service, le '
                              'calage altimétrique (QNH), le code SSR (code du transpondeur), un nouveau canal, '
                              'un niveau, un cap, une vitesse et le niveau de transition, même s’il vient de '
                              'l’ATIS (message d’aérodrome diffusé en continu). Pour « maintenez avant », ROGER '
                              'ou WILCO ne suffisent pas. Un simple accusé de réception ne remplace pas ces '
                              'éléments. Inclure son indicatif selon la procédure de radiotéléphonie ; le '
                              'contrôleur écoute et corrige les écarts.\n'
                              '\n'
                              '### Détecter omission et substitution\n'
                              'Exemple écrit : « AER321, cap 250, maintenez 4 000 ft, QNH 1014, code 4251 ». '
                              'Réponse analysée : « Cap 250, je maintiens 4 000 ft, QNH 1041, AER321 ». Deux '
                              'défauts distincts : QNH substitué et code omis. Un contrôle qui ne vérifie que le '
                              "nombre d'éléments peut manquer la substitution ; un contrôle qui ne compare que "
                              "les valeurs présentes peut manquer l'omission. La boucle doit permettre de "
                              'corriger les deux.\n'
                              '\n'
                              'ROGER veut dire « j’ai tout reçu » ; WILCO, « compris, j’exécute ». Ni l’un ni '
                              'l’autre ne remplace un collationnement requis, et l’on ne répond pas WILCO à une '
                              "instruction que l’on ne peut pas exécuter. ATTENDEZ (STANDBY) n'accorde ni ne "
                              "refuse rien : la demande reste en attente, et l'on rappelle si l'attente est "
                              'longue.\n'
                              '\n'
                              '### Comparer trois traces\n'
                              'L’instruction reçue, la réponse émise et le réglage effectué sont trois traces '
                              'distinctes. Un réglage juste ne répare pas une valeur mal collationnée : le '
                              'contrôleur a entendu autre chose. Inversement, un collationnement fidèle ne '
                              'prouve pas que le sélecteur affiche la bonne valeur. Vérifier chaque paramètre et '
                              'chaque action dans les trois traces ; un élément absent du collationnement n’est '
                              'pas la même erreur qu’une valeur substituée au réglage.',
                   'content_en': 'A readback repeats to the controller what you received, so that it can be '
                                 'checked. SERA.8015(e) requires readback of route clearances and of everything '
                                 'concerning a runway: entering it, landing on it, taking off from it, holding '
                                 'short of it, crossing it, taxiing or backtracking on it. The runway in use, '
                                 'altimeter setting (QNH), SSR code (transponder code), a new channel, a level, '
                                 'a heading, a speed and the transition level, even when it comes from the ATIS '
                                 '(recorded aerodrome broadcast), must also be read back. For “hold short”, '
                                 'ROGER or WILCO is not enough. A simple acknowledgement does not replace these '
                                 'elements. Include your callsign in accordance with radiotelephony procedure; '
                                 'the controller listens and corrects discrepancies.\n'
                                 '\n'
                                 '### Detect omission and substitution\n'
                                 'Written example: “AER321, heading 250, maintain 4,000 ft, QNH 1014, squawk '
                                 '4251”. Analysed reply: “Heading 250, maintaining 4,000 ft, QNH 1041, AER321”. '
                                 'Two defects: substituted QNH and omitted code. Counting items alone may miss '
                                 'substitution; comparing only stated values may miss omission. The loop must '
                                 'repair both.\n'
                                 '\n'
                                 'ROGER means “I have received everything”; WILCO, “understood, will comply”. '
                                 'Neither replaces a required readback, and you do not answer WILCO to an '
                                 'instruction you cannot carry out. STANDBY neither approves nor denies '
                                 'anything: the request remains pending, and you call again if the wait is '
                                 'long.\n'
                                 '\n'
                                 '### Compare three records\n'
                                 'The received instruction, transmitted reply and actual selection are separate '
                                 'records. A correct selection does not repair an incorrect readback: the '
                                 'controller heard something else. Conversely, accurate readback does not prove '
                                 'that the selector shows the correct value. Check each parameter and action '
                                 'across all three records; an item missing from readback is a different error '
                                 'from a substituted selection.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 090',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_090_001_C03',
                   'title': 'Fermer la boucle',
                   'title_en': 'Close the loop',
                   'content': 'Exemple : AER123 reçoit cap 270, maintien 3 000 ft, QNH 1016. Son collationnement '
                              'indique par erreur 2 000 ft. Le contrôleur doit corriger cet écart ; le pilote '
                              'doit comprendre et collationner la correction. Une absence de correction entendue '
                              'ne justifie pas de conserver un doute. En cas de clairance impossible à '
                              'respecter, informer le contrôle aérien (ATC) et demander une solution adaptée, '
                              'sans accepter silencieusement.\n'
                              '\n'
                              '### Corriger sans perdre les éléments inchangés\n'
                              'Reprendre le cas AER321 : cap 250, 4 000 ft, 170 kt. Puis « cap 260, correction, '
                              'cap 270 ». Le cap corrigé est 270 ; niveau et vitesse ne sont pas modifiés par '
                              'cette seule correction. Un collationnement « cap 260 » conserve une version '
                              'explicitement corrigée. Une correction du contrôleur doit être comprise et '
                              "répétée ; s'il manque la valeur corrigée, demander sa répétition.\n"
                              '\n'
                              '**Travail sans les réponses :** noter les trois paramètres, barrer uniquement '
                              "ceux qui changent, puis relire l'état obtenu. Ensuite analyser le dialogue dans "
                              "les QCM avec de nouveaux indicatifs et chiffres. Ne pas confondre l'état autorisé "
                              "avec l'état réel de l'avion : le premier décrit l'instruction, le second exige "
                              'surveillance et exécution.\n'
                              '\n'
                              '### Un désaccord reçu ne fournit pas la valeur manquante\n'
                              'Dans une correction de collationnement, « NÉGATIF, JE RÉPÈTE » (NEGATIVE, I SAY '
                              'AGAIN) annonce la version correcte qui suit ; « RÉPÉTEZ » (SAY AGAIN) demande une '
                              'répétition. Si la version correcte est masquée, on sait qu’il y a un écart sans '
                              'connaître sa résolution. Noter séparément la dernière instruction confirmée et la '
                              'modification à clarifier ; demander la partie manquante sans présenter la valeur '
                              'rejetée comme confirmée. En attendant, garder l’altitude et le cap en vigueur : '
                              'on ne commence pas une descente sans en connaître la limite. La tenue de cette '
                              'trace ne remplace pas le pilotage ni la prise en compte d’une urgence réelle.',
                   'content_en': 'Example: AER123 receives heading 270, maintain 3,000 ft, QNH 1016. Its '
                                 'readback incorrectly states 2,000 ft. The controller must correct the '
                                 'discrepancy; the pilot must understand and read back the correction. Not '
                                 'hearing a correction does not resolve an existing doubt. If unable to comply '
                                 'with a clearance, inform air traffic control (ATC) and request a suitable '
                                 'alternative rather than silently accepting.\n'
                                 '\n'
                                 '### Correct without losing unchanged items\n'
                                 'Return to AER321: heading 250, 4,000 ft, 170 kt. Then “heading 260, '
                                 'correction, heading 270”. Corrected heading is 270; this correction alone does '
                                 'not change level or speed. Reading back 260 retains a version explicitly '
                                 'corrected. An ATC correction must be understood and read back; request '
                                 'repetition if its value is missing.\n'
                                 '\n'
                                 '**Work before seeing answers:** record the three parameters, cross out only '
                                 'amended ones and read the resulting state. Then analyse MCQ exchanges with new '
                                 'callsigns and numbers. Distinguish the cleared state from actual aircraft '
                                 'state: the first describes instructions, the second needs monitoring and '
                                 'execution.\n'
                                 '\n'
                                 '### Hearing disagreement does not supply the missing value\n'
                                 'In a readback correction, “NEGATIVE, I SAY AGAIN” introduces the correct '
                                 'version that follows; “SAY AGAIN” requests repetition. If the correct version '
                                 'is blocked, the discrepancy is known but its resolution is not. Record the '
                                 'last confirmed instruction separately from the amendment awaiting '
                                 'clarification; request the missing part without presenting the rejected value '
                                 'as confirmed. Meanwhile, keep the altitude and heading in force: do not start '
                                 'a descent without knowing its limit. Keeping this record does not replace '
                                 'aircraft control or responding to an actual emergency.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 090',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_090_001_C04',
                   'title': 'Distinguer les autorisations',
                   'title_en': 'Distinguish authorisations',
                   'content': 'Une autorisation de roulage vers un point d’attente ne constitue pas une '
                              'autorisation de traverser la piste. Une clairance d’approche ne constitue pas une '
                              'autorisation d’atterrir : « continuez l’approche » laisse descendre, mais sans « '
                              'autorisé atterrissage », on remet les gaz. Préparer le changement de fréquence, '
                              'vérifier le canal assigné et établir le contact requis. Si le contact échoue, '
                              'appliquer les procédures de communication et de panne pertinentes ; ne pas '
                              'inventer une nouvelle clairance. Le pilote reste responsable de la conduite sûre '
                              'du vol.\n'
                              '\n'
                              '### Identifier une limite, une condition et une impossibilité\n'
                              "« Roulez point d'attente piste 18 » ne décrit pas une traversée ; « alignez-vous "
                              "et attendez » n'autorise pas le décollage. Lorsqu'une clairance conditionnelle "
                              'est utilisée selon les règles applicables, sa condition fait partie de son sens. '
                              'Elle se donne toujours dans le même ordre : indicatif, condition, clairance, bref '
                              "rappel de la condition. Sur une piste en service, elle n'est possible que si le "
                              "pilote et le contrôleur voient le trafic concerné : l'identifier, puis garder la "
                              'condition au collationnement. Une condition non comprise ne doit pas devenir une '
                              'autorisation inconditionnelle.\n'
                              '\n'
                              '**Cas de contrainte :** une vitesse demandée est sous la vitesse minimale '
                              'applicable à la configuration donnée. Dire IMPOSSIBLE (UNABLE en anglais), donner '
                              "la raison et proposer une valeur que l'on peut tenir ; ne pas accepter puis "
                              'improviser une autre vitesse en silence. Si un changement de canal échoue, '
                              'rechercher le contact selon les procédures prévues, en conservant la distinction '
                              'entre communication et clairance. La charge de travail ne justifie pas de '
                              'transformer une supposition en donnée confirmée.\n'
                              '\n'
                              '### Une demande reste une demande\n'
                              'Une consigne de l’exploitation ou une préférence du client peut conduire à '
                              'demander une autre route ; elle ne modifie pas la clairance ATC. De même, une '
                              'proposition de vitesse réalisable reste à traiter avec l’ATC : le fait de la '
                              'transmettre ne la rend pas assignée. Séparer ce qui est souhaité, faisable et '
                              'autorisé évite qu’une pression d’horaire devienne une permission supposée. Les '
                              'contraintes de sécurité et les procédures applicables restent à vérifier.',
                   'content_en': 'Taxi clearance to a holding point is not clearance to cross the runway. '
                                 'Approach clearance is not landing clearance: “continue approach” lets you '
                                 'descend, but without “cleared to land” you go around. Prepare a frequency '
                                 'change, verify the assigned channel and establish the required contact. If '
                                 'contact fails, apply the relevant communication and failure procedures; do not '
                                 'invent a new clearance. The pilot remains responsible for safe conduct of the '
                                 'flight.\n'
                                 '\n'
                                 '### Identify a limit, condition and inability\n'
                                 '“Taxi holding point runway 18” does not clear a crossing; “line up and wait” '
                                 'does not clear take-off. Where conditional clearance is used under applicable '
                                 'rules, the condition is part of its meaning. It is always given in the same '
                                 'order: callsign, condition, clearance, brief reminder of the condition. On an '
                                 'active runway, it is possible only if both pilot and controller can see the '
                                 'traffic concerned: identify it, then keep the condition in the readback. An '
                                 'unclear condition must not become unconditional permission.\n'
                                 '\n'
                                 '**Constraint case:** an assigned speed is below the applicable minimum for the '
                                 'stated configuration. Say UNABLE, give the reason and offer a value you can '
                                 'fly, rather than accepting and silently using another speed. If a channel '
                                 'change fails, seek contact under the prescribed procedures while keeping '
                                 'communication separate from clearance. Workload does not turn an assumption '
                                 'into confirmed information.\n'
                                 '\n'
                                 '### A request remains a request\n'
                                 'An operations message or customer preference may prompt a route request; it '
                                 'does not amend an ATC clearance. Likewise, a proposed achievable speed still '
                                 'needs to be resolved with ATC: transmitting it does not make it assigned. '
                                 'Separating what is desired, feasible and cleared prevents schedule pressure '
                                 'from becoming assumed permission. Safety constraints and applicable procedures '
                                 'still need checking.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 090',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_090_001_C01',
                    'concept_title': 'Identifier le destinataire',
                    'level': 3,
                    'question': 'Vous êtes AER684. Le contrôleur vous a donné le cap 195, puis le cap 205. Vous '
                                'entendez ensuite « AER648, cap 225 ». Quel cap devez-vous suivre ?',
                    'question_en': 'You are AER684. ATC gave you heading 195, then heading 205. You then hear '
                                   '“AER648, heading 225”. Which heading must you fly?',
                    'options': ['205, le dernier cap donné à AER684',
                                '225, le dernier cap donné sur la fréquence',
                                '225, une fois collationné avec votre indicatif',
                                '195, car AER648 vient de recevoir le 225'],
                    'options_en': ['205, the last heading given to AER684',
                                   '225, the last heading given on the frequency',
                                   '225, once read back with your callsign',
                                   '195, because AER648 has just been given 225'],
                    'correct_answer': '205, le dernier cap donné à AER684',
                    'explanation': '« Cap 225 » s’adresse à AER648, un indicatif qui ressemble au vôtre : votre '
                                   'dernière instruction reste 205. Une valeur entendue sur la fréquence ne vous '
                                   'concerne que si votre indicatif est cité ; la collationner à la place de '
                                   'l’autre avion ne vous l’attribue pas et sème la confusion. 195 a été '
                                   'remplacé par 205 : un message destiné à un autre avion ne le rétablit pas.',
                    'explanation_en': '“Heading 225” is for AER648, a callsign similar to yours: your last '
                                      'instruction remains 205. A value heard on the frequency concerns you only '
                                      'if your callsign is used; reading it back instead of the other aircraft '
                                      'does not assign it to you and causes confusion. 195 was replaced by 205: '
                                      'a message meant for another aircraft does not bring it back.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C01',
                    'concept_title': 'Identifier le destinataire',
                    'level': 3,
                    'question': 'Vous êtes AER684 et vous recevez « cap 200, descendez [inaudible], QNH 1006 ». '
                                'Vous aviez prévu 6 500 ft, et l’avion précédent a reçu 4 500 ft. Que '
                                'répondez-vous ?',
                    'question_en': 'You are AER684 and you receive “heading 200, descend [unreadable], QNH '
                                   '1006”. You had planned 6,500 ft, and the preceding aircraft was given 4,500 '
                                   'ft. What do you reply?',
                    'options': ['Cap 200, QNH 1006, je descends 6 500 ft, confirmez, AER684',
                                'Cap 200, QNH 1006, je descends 4 500 ft, confirmez, AER684',
                                'Cap 200, QNH 1006, je descends, répétez l’altitude, AER684',
                                'Cap 200, QNH 1006, répétez l’altitude, AER684'],
                    'options_en': ['Heading 200, QNH 1006, descending 6,500 ft, confirm, AER684',
                                   'Heading 200, QNH 1006, descending 4,500 ft, confirm, AER684',
                                   'Heading 200, QNH 1006, descending, say again altitude, AER684',
                                   'Heading 200, QNH 1006, say again altitude, AER684'],
                    'correct_answer': 'Cap 200, QNH 1006, répétez l’altitude, AER684',
                    'explanation': 'Collationnez ce que vous avez compris et faites répéter ce qui manque. 6 500 '
                                   'ft vient de votre préparation et 4 500 ft de la clairance d’un autre avion : '
                                   'ni l’un ni l’autre n’est votre instruction. Ajouter « confirmez » ne suffit '
                                   'pas : vous annoncez déjà une descente vers une valeur devinée, et le '
                                   'contrôleur peut laisser passer l’erreur. Et l’on ne commence pas à descendre '
                                   'sans savoir jusqu’où.',
                    'explanation_en': 'Read back what you understood and ask for what is missing to be repeated. '
                                      '6,500 ft comes from your planning and 4,500 ft from another aircraft’s '
                                      'clearance: neither is your instruction. Adding “confirm” is not enough: '
                                      'you are already announcing a descent to a guessed value, and ATC may miss '
                                      'the error. And you do not start descending without knowing how far.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C01',
                    'concept_title': 'Identifier le destinataire',
                    'level': 3,
                    'question': 'Vous êtes AER684, au FL080, et vous demandez le FL100. Le contrôleur répond « '
                                'ATTENDEZ » (STANDBY), puis autorise AER648 au FL120. Que faites-vous ?',
                    'question_en': 'You are AER684, at FL080, and you request FL100. ATC replies “STANDBY”, then '
                                   'clears AER648 to FL120. What do you do?',
                    'options': ['Vous montez au FL120, car cette clairance est pour vous',
                                'Vous restez au FL080, car votre demande est refusée',
                                'Vous restez au FL080, car votre demande est en attente',
                                'Vous montez au FL100, car votre demande est acceptée'],
                    'options_en': ['You climb to FL120, because this clearance is for you',
                                   'You stay at FL080, because your request is denied',
                                   'You stay at FL080, because your request is pending',
                                   'You climb to FL100, because your request is granted'],
                    'correct_answer': 'Vous restez au FL080, car votre demande est en attente',
                    'explanation': '« ATTENDEZ » veut dire que le contrôleur vous rappellera : ce n’est ni un '
                                   'accord, ni un refus. Vous gardez donc le FL080, et vous rappelez si '
                                   'l’attente se prolonge. Croire à un refus vous ferait renoncer à une demande '
                                   'encore étudiée ; croire à un accord vous ferait monter sans clairance. Le '
                                   'FL120 est pour AER648, dont l’indicatif ressemble au vôtre.',
                    'explanation_en': '“STANDBY” means that ATC will call you back: it is neither an approval '
                                      'nor a denial. You therefore keep FL080, and call again if the wait gets '
                                      'long. Taking it as a denial would make you give up a request still being '
                                      'considered; taking it as an approval would make you climb without a '
                                      'clearance. FL120 is for AER648, whose callsign is similar to yours.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C02',
                    'concept_title': 'Collationner les éléments de sécurité',
                    'level': 3,
                    'question': 'Le contrôleur dit « AER452, cap 230, maintenez 5 000 ft, QNH 1008 ». Quel '
                                'collationnement est correct ?',
                    'question_en': 'ATC says “AER452, heading 230, maintain 5,000 ft, QNH 1008”. Which readback '
                                   'is correct?',
                    'options': ['Cap 230, je descends 5 000 ft, QNH 1008, AER452',
                                'Cap 230, je maintiens 5 000 ft, QNH 1008, AER452',
                                'Cap 230, je descends 5 000 ft, QNH 1018, AER452',
                                'Cap 230, je maintiens 5 000 ft, QNH 1018, AER452'],
                    'options_en': ['Heading 230, descending 5,000 ft, QNH 1008, AER452',
                                   'Heading 230, maintaining 5,000 ft, QNH 1008, AER452',
                                   'Heading 230, descending 5,000 ft, QNH 1018, AER452',
                                   'Heading 230, maintaining 5,000 ft, QNH 1018, AER452'],
                    'correct_answer': 'Cap 230, je maintiens 5 000 ft, QNH 1008, AER452',
                    'explanation': 'Le cap, le niveau et le calage altimétrique se collationnent toujours '
                                   '(SERA.8015 e)), avec votre indicatif et sans changer ni valeur ni verbe. « '
                                   'Je descends » transforme un palier en descente : le contrôleur croirait que '
                                   'vous quittez votre altitude. 1018 au lieu de 1008, c’est 10 hPa d’écart, '
                                   'près de 300 ft d’erreur d’altitude. Une réponse complète peut donc être '
                                   'fausse : comparez chaque valeur.',
                    'explanation_en': 'Heading, level and altimeter setting must always be read back '
                                      '(SERA.8015(e)), with your callsign and without changing any value or '
                                      'verb. “Descending” turns level flight into a descent: ATC would believe '
                                      'that you are leaving your altitude. 1018 instead of 1008 is a 10 hPa '
                                      'difference, nearly 300 ft of altitude error. A complete reply can '
                                      'therefore be wrong: compare each value.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C02',
                    'concept_title': 'Collationner les éléments de sécurité',
                    'level': 3,
                    'question': 'Le contrôleur vous donne le code 4621. Vous affichez bien 4621, mais vous '
                                'collationnez « 4612 ». Que faites-vous ?',
                    'question_en': 'ATC gives you squawk 4621. You select 4621 correctly, but you read back '
                                   '“4612”. What do you do?',
                    'options': ['Vous gardez 4621 affiché et redites « 4621 »',
                                'Vous gardez 4621 affiché, sans rappeler le contrôleur',
                                'Vous affichez 4612, sans rappeler le contrôleur',
                                'Vous affichez 4612 et redites « 4612 »'],
                    'options_en': ['You keep 4621 selected and say “4621” again',
                                   'You keep 4621 selected, without calling ATC back',
                                   'You select 4612, without calling ATC back',
                                   'You select 4612 and say “4612” again'],
                    'correct_answer': 'Vous gardez 4621 affiché et redites « 4621 »',
                    'explanation': 'Le code assigné est 4621 : votre réglage est bon, c’est votre parole qui est '
                                   'fausse. Le contrôleur a entendu 4612 : corrigez tout de suite, sans attendre '
                                   'qu’il relève l’écart. Afficher 4612 changerait une erreur de parole en '
                                   'erreur de réglage, et le redire la confirmerait. Se taire parce que le '
                                   'réglage est juste laisse au contrôleur une information fausse.',
                    'explanation_en': 'The code assigned is 4621: your selection is right, it is your words that '
                                      'are wrong. ATC heard 4612: correct it at once, without waiting for the '
                                      'discrepancy to be noticed. Selecting 4612 would turn a spoken error into '
                                      'a wrong setting, and saying it again would confirm it. Keeping silent '
                                      'because the selection is right leaves ATC with false information.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C02',
                    'concept_title': 'Collationner les éléments de sécurité',
                    'level': 3,
                    'question': 'Le contrôleur vous transfère sur 128.305. Par erreur, vous collationnez 128.350 '
                                'et vous affichez ce canal. Vous vous en apercevez avant de changer de '
                                'fréquence. Que faites-vous ?',
                    'question_en': 'ATC transfers you to 128.305. By mistake, you read back 128.350 and select '
                                   'that channel. You notice before changing frequency. What do you do?',
                    'options': ['Vous affichez 128.305, sans corriger le collationnement',
                                'Vous gardez 128.350 affiché et redites « 128.350 »',
                                'Vous gardez 128.350 affiché, mais redites « 128.305 »',
                                'Vous affichez 128.305 et redites « 128.305 »'],
                    'options_en': ['You select 128.305, without correcting the readback',
                                   'You keep 128.350 selected and say “128.350” again',
                                   'You keep 128.350 selected, but say “128.305”',
                                   'You select 128.305 and say “128.305”'],
                    'correct_answer': 'Vous affichez 128.305 et redites « 128.305 »',
                    'explanation': 'Deux choses sont fausses : ce que le contrôleur a entendu et ce que vous '
                                   'avez affiché. Corriger seulement l’affichage lui laisse un mauvais '
                                   'collationnement ; corriger seulement la parole vous envoie sur un mauvais '
                                   'canal ; redire 128.350 confirme l’erreur. Un nouveau canal se collationne '
                                   'toujours (SERA.8015 e)). Une fois les deux corrigés, vous changez de canal '
                                   'et vous appelez.',
                    'explanation_en': 'Two things are wrong: what ATC heard and what you selected. Correcting '
                                      'only the selection leaves ATC with a wrong readback; correcting only the '
                                      'words sends you to a wrong channel; saying 128.350 again confirms the '
                                      'error. A new channel must always be read back (SERA.8015(e)). Once both '
                                      'are corrected, change channel and call.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C02',
                    'concept_title': 'Collationner les éléments de sécurité',
                    'level': 3,
                    'question': 'Au roulage, le contrôleur dit « AER684, roulez via B, maintenez avant la piste '
                                '27 ». Vous répondez « via B, je traverse la piste 27, AER684 ». Vous êtes '
                                'encore avant le point d’attente. Que dites-vous, et que faites-vous ?',
                    'question_en': 'While taxiing, ATC says “AER684, taxi via B, hold short of runway 27”. You '
                                   'reply “via B, crossing runway 27, AER684”. You are still before the holding '
                                   'point. What do you say, and what do you do?',
                    'options': ['« Je maintiens avant piste 27 », puis traversée si elle est libre',
                                '« WILCO, piste 27 », puis arrêt au point d’attente',
                                '« Je maintiens avant piste 27 », puis arrêt au point d’attente',
                                '« WILCO, piste 27 », puis traversée si elle est libre'],
                    'options_en': ['“Holding short of runway 27”, then cross if it is clear',
                                   '“WILCO, runway 27”, then stop at the holding point',
                                   '“Holding short of runway 27”, then stop at the holding point',
                                   '“WILCO, runway 27”, then cross if it is clear'],
                    'correct_answer': '« Je maintiens avant piste 27 », puis arrêt au point d’attente',
                    'explanation': '« Maintenez avant » vous interdit d’entrer sur la piste, et vous avez dit le '
                                   'contraire : corrigez en répétant l’instruction elle-même, puis arrêtez-vous '
                                   'au point d’attente. WILCO ou ROGER ne suffisent pas pour cette instruction : '
                                   'le contrôleur ne saurait pas ce que vous avez compris. Une piste libre '
                                   'n’autorise pas à traverser : il faut une clairance de traversée.',
                    'explanation_en': '“Hold short” forbids you to enter the runway, and you said the opposite: '
                                      'correct it by reading back the instruction itself, then stop at the '
                                      'holding point. WILCO or ROGER is not enough for this instruction: ATC '
                                      'would not know what you understood. A clear runway does not authorise '
                                      'crossing: a crossing clearance is needed.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C03',
                    'concept_title': 'Fermer la boucle',
                    'level': 3,
                    'question': 'Vous êtes AER684, au cap 095, à 5 500 ft et 165 kt. Le contrôleur vous dit de '
                                'monter à 6 500 ft, puis donne « cap 145, 155 kt » à AER648. Vous demandez '
                                'direct LUMET ; il répond « ATTENDEZ », puis vous donne le cap 105. Que '
                                'devez-vous suivre ?',
                    'question_en': 'You are AER684, heading 095, at 5,500 ft and 165 kt. ATC tells you to climb '
                                   'to 6,500 ft, then gives “heading 145, 155 kt” to AER648. You request direct '
                                   'LUMET; ATC replies “STANDBY”, then gives you heading 105. What must you '
                                   'follow?',
                    'options': ['Direct LUMET / 6 500 ft / 155 kt',
                                'Cap 105 / 6 500 ft / 165 kt',
                                'Cap 105 / 5 500 ft / 155 kt',
                                'Direct LUMET / 5 500 ft / 165 kt'],
                    'options_en': ['Direct LUMET / 6,500 ft / 155 kt',
                                   'Heading 105 / 6,500 ft / 165 kt',
                                   'Heading 105 / 5,500 ft / 155 kt',
                                   'Direct LUMET / 5,500 ft / 165 kt'],
                    'correct_answer': 'Cap 105 / 6 500 ft / 165 kt',
                    'explanation': 'Ne retenez que ce qui vous est adressé : la montée à 6 500 ft, puis le cap '
                                   '105. Votre vitesse reste 165 kt, car 155 kt était pour AER648. « ATTENDEZ » '
                                   'n’autorise pas le direct vers LUMET : la demande reste en attente. Garder 5 '
                                   '500 ft oublie la montée, que rien n’a annulée.',
                    'explanation_en': 'Keep only what is addressed to you: the climb to 6,500 ft, then heading '
                                      '105. Your speed remains 165 kt, since 155 kt was for AER648. “STANDBY” '
                                      'does not clear you direct to LUMET: the request remains pending. Keeping '
                                      '5,500 ft forgets the climb, which nothing has cancelled.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C03',
                    'concept_title': 'Fermer la boucle',
                    'level': 3,
                    'question': 'Le contrôleur vous donne le cap 165, le QNH 1020 et le canal 134.080. Vous '
                                'répondez « QNH 1020, 134.080, AER684 ». Vous avez affiché : cap 165, QNH 1020, '
                                'canal 134.800. Quelles erreurs devez-vous corriger ?',
                    'question_en': 'ATC gives you heading 165, QNH 1020 and channel 134.080. You reply “QNH '
                                   '1020, 134.080, AER684”. You have selected: heading 165, QNH 1020, channel '
                                   '134.800. Which errors must you correct?',
                    'options': ['Cap omis dans la réponse ; canal faux au réglage',
                                'Cap omis dans la réponse ; canal faux dans la réponse',
                                'QNH omis dans la réponse ; canal faux au réglage',
                                'QNH omis dans la réponse ; canal faux dans la réponse'],
                    'options_en': ['Heading missing from the reply; wrong channel selected',
                                   'Heading missing from the reply; wrong channel in the reply',
                                   'QNH missing from the reply; wrong channel selected',
                                   'QNH missing from the reply; wrong channel in the reply'],
                    'correct_answer': 'Cap omis dans la réponse ; canal faux au réglage',
                    'explanation': 'Comparez l’instruction à votre réponse, puis à vos réglages. Dans la '
                                   'réponse, il manque le cap ; le QNH 1020 y est. Dans les réglages, 134.800 '
                                   'remplace 134.080, alors que vous aviez bien collationné le canal. Un cap '
                                   'affiché ne remplace pas un cap collationné, et un bon collationnement ne '
                                   'prouve pas un bon réglage.',
                    'explanation_en': 'Compare the instruction with your reply, then with your selections. In '
                                      'the reply, the heading is missing; QNH 1020 is there. In the selections, '
                                      '134.800 replaces 134.080, although you read the channel back correctly. A '
                                      'selected heading does not replace a heading read back, and a correct '
                                      'readback does not prove a correct selection.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C03',
                    'concept_title': 'Fermer la boucle',
                    'level': 3,
                    'question': 'Le contrôleur vous demande 135 kt. Dans votre configuration, que vous ne pouvez '
                                'pas changer maintenant, la vitesse minimale est 142 kt ; vous pouvez tenir 145 '
                                'kt. Que répondez-vous ?',
                    'question_en': 'ATC asks you for 135 kt. In your configuration, which you cannot change now, '
                                   'minimum speed is 142 kt; you can fly 145 kt. What do you reply?',
                    'options': ['WILCO 135 kt, minimum 142 kt, je demande 145 kt, AER684',
                                'WILCO 135 kt, minimum 142 kt, je maintiens 145 kt, AER684',
                                'IMPOSSIBLE 135 kt, minimum 142 kt, je maintiens 145 kt, AER684',
                                'IMPOSSIBLE 135 kt, minimum 142 kt, je demande 145 kt, AER684'],
                    'options_en': ['WILCO 135 kt, minimum 142 kt, request 145 kt, AER684',
                                   'WILCO 135 kt, minimum 142 kt, maintaining 145 kt, AER684',
                                   'UNABLE 135 kt, minimum 142 kt, maintaining 145 kt, AER684',
                                   'UNABLE 135 kt, minimum 142 kt, request 145 kt, AER684'],
                    'correct_answer': 'IMPOSSIBLE 135 kt, minimum 142 kt, je demande 145 kt, AER684',
                    'explanation': '135 kt est sous votre vitesse minimale : dites IMPOSSIBLE (UNABLE en '
                                   'anglais), donnez la raison et proposez ce que vous pouvez tenir. WILCO '
                                   'signifie « compris, j’exécute » : l’employer ici promet une vitesse que vous '
                                   'ne pouvez pas voler. « Je maintiens 145 kt » prend cette vitesse de '
                                   'vous-même ; elle reste une demande tant que le contrôleur ne l’a pas '
                                   'accordée.',
                    'explanation_en': '135 kt is below your minimum speed: say UNABLE, give the reason and offer '
                                      'what you can fly. WILCO means “understood, will comply”: using it here '
                                      'promises a speed you cannot fly. “Maintaining 145 kt” takes that speed on '
                                      'your own; it remains a request until ATC approves it.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C03',
                    'concept_title': 'Fermer la boucle',
                    'level': 3,
                    'question': 'Vous êtes en palier à 7 500 ft. Vous collationnez « je descends 4 500 ft ». Le '
                                'contrôleur répond « NÉGATIF, JE RÉPÈTE, descendez [inaudible] ». Que '
                                'répondez-vous, et que faites-vous en attendant ?',
                    'question_en': 'You are level at 7,500 ft. You read back “descending 4,500 ft”. ATC replies '
                                   '“NEGATIVE, I SAY AGAIN, descend [unreadable]”. What do you reply, and what '
                                   'do you do in the meantime?',
                    'options': ['« ROGER », et vous gardez 7 500 ft',
                                '« ROGER », et vous commencez à descendre',
                                '« Répétez l’altitude », et vous gardez 7 500 ft',
                                '« Répétez l’altitude », et vous commencez à descendre'],
                    'options_en': ['“ROGER”, and you keep 7,500 ft',
                                   '“ROGER”, and you start to descend',
                                   '“Say again altitude”, and you keep 7,500 ft',
                                   '“Say again altitude”, and you start to descend'],
                    'correct_answer': '« Répétez l’altitude », et vous gardez 7 500 ft',
                    'explanation': '« NÉGATIF, JE RÉPÈTE » annonce que votre collationnement est faux et que la '
                                   'bonne valeur suit. Vous savez donc que 4 500 ft n’est pas la bonne altitude, '
                                   'sans connaître la bonne : faites-la répéter. ROGER voudrait dire que vous '
                                   'avez tout reçu. Une descente est bien demandée, mais on ne quitte pas son '
                                   'altitude sans savoir jusqu’où descendre.',
                    'explanation_en': '“NEGATIVE, I SAY AGAIN” announces that your readback is wrong and that '
                                      'the correct value follows. You therefore know that 4,500 ft is not the '
                                      'right altitude, without knowing which is: have it repeated. ROGER would '
                                      'mean that you received everything. A descent is indeed requested, but you '
                                      'do not leave your altitude without knowing how far to descend.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C04',
                    'concept_title': 'Distinguer les autorisations',
                    'level': 3,
                    'question': 'Au point d’attente, le contrôleur dit « alignez-vous et attendez piste 32 ». '
                                'Que vous autorise-t-il à faire ?',
                    'question_en': 'At the holding point, ATC says “line up and wait runway 32”. What does this '
                                   'authorise you to do?',
                    'options': ['Rester au point d’attente, prêt à vous aligner',
                                'Entrer sur la piste 32, puis vous y arrêter',
                                'Entrer sur la piste 32, puis décoller sans arrêt',
                                'Rester au point d’attente, puis décoller sans arrêt'],
                    'options_en': ['Stay at the holding point, ready to line up',
                                   'Enter runway 32, then stop on it',
                                   'Enter runway 32, then take off without stopping',
                                   'Stay at the holding point, then take off without stopping'],
                    'correct_answer': 'Entrer sur la piste 32, puis vous y arrêter',
                    'explanation': '« Alignez-vous et attendez » vous fait entrer sur la piste et vous placer '
                                   'dans l’axe, où vous vous arrêtez : l’autorisation de décollage est un autre '
                                   'message. Rester au point d’attente serait « maintenez avant la piste 32 ». '
                                   'Décoller sans arrêt suppose d’avoir entendu « autorisé décollage ». Avant '
                                   'd’entrer, vérifiez quand même que la piste et la finale sont libres.',
                    'explanation_en': '“Line up and wait” makes you enter the runway and position on the centre '
                                      'line, where you stop: take-off clearance is a separate message. Staying '
                                      'at the holding point would be “hold short of runway 32”. Taking off '
                                      'without stopping requires having heard “cleared for take-off”. Before '
                                      'entering, still check that the runway and final approach are clear.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C04',
                    'concept_title': 'Distinguer les autorisations',
                    'level': 3,
                    'question': 'Vous avez votre clairance d’approche. En finale, la tour dit « continuez '
                                'l’approche ». Elle parle ensuite à d’autres avions, sans plus rien vous dire. '
                                'Que faites-vous ?',
                    'question_en': 'You have your approach clearance. On final, the tower says “continue '
                                   'approach”. It then talks to other aircraft, but says nothing more to you. '
                                   'What do you do?',
                    'options': ['Poursuivre la descente, puis remettre les gaz',
                                'Poursuivre la descente, puis atterrir si la piste est libre',
                                'Tenir l’altitude, puis remettre les gaz',
                                'Tenir l’altitude, puis atterrir si la piste est libre'],
                    'options_en': ['Continue the descent, then go around',
                                   'Continue the descent, then land if the runway is clear',
                                   'Hold the altitude, then go around',
                                   'Hold the altitude, then land if the runway is clear'],
                    'correct_answer': 'Poursuivre la descente, puis remettre les gaz',
                    'explanation': '« Continuez l’approche » vous laisse descendre sur l’approche déjà '
                                   'autorisée, sans vous autoriser à atterrir : il faut entendre « autorisé '
                                   'atterrissage ». Sans ce message, vous remettez les gaz. La radio fonctionne, '
                                   'puisque vous entendez la tour : une panne radio suivrait une autre procédure '
                                   '(SERA.14083). Voir la piste libre ne remplace pas cette clairance. Tenir '
                                   'l’altitude interromprait une approche que rien n’a annulée. En pratique, '
                                   'rappelez la tour avant d’en arriver là.',
                    'explanation_en': '“Continue approach” lets you descend on the approach already cleared, '
                                      'without clearing you to land: you must hear “cleared to land”. Without '
                                      'this message, you go around. The radio works, since you can hear the '
                                      'tower: a radio failure would follow another procedure (SERA.14083). '
                                      'Seeing a clear runway does not replace that clearance. Holding the '
                                      'altitude would break off an approach that nothing has cancelled. In '
                                      'practice, call the tower again before it comes to that.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C02',
                    'concept_title': 'Collationner les éléments de sécurité',
                    'level': 3,
                    'question': 'Le contrôleur dit « AER684, derrière le bimoteur en courte finale, alignez-vous '
                                'piste 24 derrière ». Vous voyez ce bimoteur, le premier qui passera devant '
                                'vous. Quel collationnement est correct ?',
                    'question_en': 'ATC says “AER684, behind the twin on short final, line up runway 24 behind”. '
                                   'You can see this twin, the first to pass in front of you. Which readback is '
                                   'correct?',
                    'options': ['Bimoteur en courte finale en vue, je m’aligne piste 24, AER684',
                                'Bimoteur en courte finale en vue, je décolle piste 24, AER684',
                                'Derrière le bimoteur en courte finale, je décolle piste 24 derrière, AER684',
                                'Derrière le bimoteur en courte finale, je m’aligne piste 24 derrière, AER684'],
                    'options_en': ['Twin on short final in sight, lining up runway 24, AER684',
                                   'Twin on short final in sight, taking off runway 24, AER684',
                                   'Behind the twin on short final, taking off runway 24 behind, AER684',
                                   'Behind the twin on short final, lining up runway 24 behind, AER684'],
                    'correct_answer': 'Derrière le bimoteur en courte finale, je m’aligne piste 24 derrière, '
                                      'AER684',
                    'explanation': 'Le bon collationnement garde la condition (« derrière le bimoteur en courte '
                                   'finale »), l’action (« je m’aligne ») et le bref rappel (« derrière »). « '
                                   'Bimoteur en vue » ne dit pas que vous attendrez son passage : le contrôleur '
                                   'pourrait comprendre que vous entrez tout de suite. Décoller est une autre '
                                   'action : une fois aligné, l’avion n’y est pas encore autorisé.',
                    'explanation_en': 'The correct readback keeps the condition (“behind the twin on short '
                                      'final”), the action (“lining up”) and the brief reminder (“behind”). '
                                      '“Twin in sight” does not say that you will wait for it to pass: ATC might '
                                      'understand that you are entering at once. Taking off is another action: '
                                      'once lined up, the aircraft is not yet cleared for it.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'},
                   {'concept_id': 'ATPL_090_001_C04',
                    'concept_title': 'Distinguer les autorisations',
                    'level': 3,
                    'question': 'Vous êtes l’équipage d’AER736. L’annexe donne les messages radio ; les passages '
                                'masqués n’ont pas été reçus. À 10:45, quel cap, quelle altitude et quelle '
                                'vitesse sont en vigueur pour vous ?',
                    'question_en': 'You are the crew of AER736. The appendix gives the radio messages; the '
                                   'blocked passages were not received. At 10:45, which heading, altitude and '
                                   'speed are in force for you?',
                    'options': ['Cap 095 / 7 500 ft / 175 kt',
                                'Cap 095 / 8 500 ft / 185 kt',
                                'Cap à faire répéter / 7 500 ft / 185 kt',
                                'Cap à faire répéter / 8 500 ft / 175 kt'],
                    'options_en': ['Heading 095 / 7,500 ft / 175 kt',
                                   'Heading 095 / 8,500 ft / 185 kt',
                                   'Heading to be repeated / 7,500 ft / 185 kt',
                                   'Heading to be repeated / 8,500 ft / 175 kt'],
                    'correct_answer': 'Cap à faire répéter / 7 500 ft / 185 kt',
                    'explanation': '10:42 : 7 500 ft et cap 075. 10:43 : 175 kt est pour AER763, vous gardez 185 '
                                   'kt. 10:44 : un nouveau cap vous est donné, mais vous ne l’avez pas reçu. '
                                   '10:45 : votre « 095 » est refusé et la bonne valeur manque toujours : '
                                   'faites-la répéter. 095 reprend la valeur refusée, 175 se trompe d’avion, 8 '
                                   '500 oublie la descente.',
                    'explanation_en': '10:42: 7,500 ft and heading 075. 10:43: 175 kt is for AER763, you keep '
                                      '185 kt. 10:44: a new heading is given to you, but you did not receive it. '
                                      '10:45: your “095” is rejected and the correct value is still missing: ask '
                                      'for it to be repeated. 095 uses the rejected value, 175 is for another '
                                      'aircraft, 8,500 forgets the descent.',
                    'use_exercise_svg': False,
                    'tags': ['ATPL', 'exam-mcq', 'exam-subject:090'],
                    'practice_format': 'mcq',
                    'source_references': ['https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?page=8',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-aircrew-regulation-eu-no?kw=ppl&page=67',
                                          'https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-standardised-european?erules-id=ERULES-1963177438-9888',
                                          'https://www.ecologie.gouv.fr/sites/default/files/documents/sera_complet_version17012026.pdf'],
                    'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — Subject 090'}]}
    original = data["metadata"]["module_id"]
    module = program + "_090_001"
    data["metadata"].update(program=program, module_id=module)
    for c in data["concepts"]:
        c["concept_id"] = c["concept_id"].replace(original, module)
    for q in data["questions"]:
        q["concept_id"] = q["concept_id"].replace(original, module)
    save(data)
    path = ROOT / 'content/fr' / program.lower() / 'communications' / (module+'_application.json')
    saved = json.loads(path.read_text(encoding='utf-8'))
    stem = module.lower().replace('_','-') + '-radio-log.svg'
    for field, folder, label in [('question','','journal radio'),('question_en','en/','radio log')]:
        saved['questions'][14][field] += f'\n\n![{module} — {label}](/illustrations/{folder}{stem})'
    path.write_text(json.dumps(saved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
