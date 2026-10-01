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
                                   'alt': 'Clairances et boucle de collationnement'}},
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
                              'Exemple fictif : AER321 a reçu cap 250, 4 000 ft, 170 kt. AER312 reçoit ensuite '
                              "cap 280. Le cap d'AER321 reste 250 : la dernière valeur entendue sur la fréquence "
                              "n'est pas nécessairement sa dernière instruction. Si seul le destinataire est "
                              "masqué, faire lever le doute avant d'attribuer la nouvelle instruction. "
                              "L'abréviation d'un indicatif d'immatriculation peut être initiée par le sol dans "
                              'les conditions SERA ; un indicatif exploitant + numéro de vol comme AER321 ne '
                              "s'abrège pas.",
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
                                 'Fictional example: AER321 has heading 250, 4,000 ft and 170 kt. AER312 then '
                                 'receives heading 280. AER321 keeps 250: the latest number heard is not '
                                 'necessarily its latest instruction. If only the addressee is blocked, resolve '
                                 'that uncertainty before assigning the amendment. Ground may initiate a '
                                 'registration abbreviation under SERA conditions; an '
                                 'operator-plus-flight-number callsign such as AER321 is not abbreviated.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 090',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_090_001_C02',
                   'title': 'Collationner les éléments de sécurité',
                   'title_en': 'Read back safety-related elements',
                   'content': 'SERA.8015(e) impose le collationnement des clairances de route et des '
                              'autorisations ou instructions relatives aux pistes, notamment entrée, traversée '
                              'et maintien avant piste. Sont aussi concernés piste en service, calage '
                              'altimétrique, code SSR, nouveau canal de communication, niveau, cap, vitesse et '
                              'niveau de transition. Un simple accusé de réception ne remplace pas ces éléments. '
                              'Inclure son indicatif selon la procédure de radiotéléphonie ; le contrôleur '
                              'écoute et corrige les écarts.\n'
                              '\n'
                              '### Détecter omission et substitution\n'
                              'Exemple écrit : « AER321, cap 250, maintenez 4 000 ft, QNH 1014, code 4251 ». '
                              'Réponse analysée : « Cap 250, maintenons 4 000 ft, QNH 1041, AER321 ». Deux '
                              'défauts distincts : QNH substitué et code omis. Un contrôle qui ne vérifie que le '
                              "nombre d'éléments peut manquer la substitution ; un contrôle qui ne compare que "
                              "les valeurs présentes peut manquer l'omission. La boucle doit permettre de "
                              'corriger les deux.\n'
                              '\n'
                              "ROGER accuse réception sans répéter les valeurs ; WILCO n'est pas un substitut au "
                              "collationnement requis. STANDBY n'accorde aucune demande en attente. Les nombres "
                              'écrits dans les exercices ne dispensent pas de la prononciation réglementaire en '
                              'entraînement oral.\n'
                              '\n'
                              '### Comparer trois traces\n'
                              'L’instruction reçue, la réponse émise et le réglage effectué sont trois traces '
                              'distinctes. Un réglage juste ne répare pas une valeur mal collationnée : le '
                              'contrôleur a entendu autre chose. Inversement, un collationnement fidèle ne '
                              'prouve pas que le sélecteur affiche la bonne valeur. Vérifier chaque paramètre et '
                              'chaque action dans les trois traces ; un élément absent du collationnement n’est '
                              'pas la même erreur qu’une valeur substituée au réglage.',
                   'content_en': 'SERA.8015(e) requires readback of route clearances and runway clearances or '
                                 'instructions, including entry, crossing and holding short. The runway in use, '
                                 'altimeter setting, SSR code, newly assigned communication channel, level, '
                                 'heading, speed and transition level are also included. A simple '
                                 'acknowledgement does not replace these elements. Include your callsign in '
                                 'accordance with radiotelephony procedure; the controller listens and corrects '
                                 'discrepancies.\n'
                                 '\n'
                                 '### Detect omission and substitution\n'
                                 'Written example: “AER321, heading 250, maintain 4,000 ft, QNH 1014, squawk '
                                 '4251”. Analysed reply: “Heading 250, maintaining 4,000 ft, QNH 1041, AER321”. '
                                 'Two defects: substituted QNH and omitted code. Counting items alone may miss '
                                 'substitution; comparing only stated values may miss omission. The loop must '
                                 'repair both.\n'
                                 '\n'
                                 'ROGER acknowledges receipt without repeating values; WILCO does not substitute '
                                 'for required readback. STANDBY grants no pending request. Printed numbers do '
                                 'not replace prescribed pronunciation in oral practice.\n'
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
                   'content': 'Exemple pédagogique, hors phraséologie complète : AER123 reçoit cap 270, maintien '
                              '3 000 ft, QNH 1016. Son collationnement indique par erreur 2 000 ft. Le '
                              'contrôleur doit corriger cet écart ; le pilote doit comprendre et collationner la '
                              'correction. Une absence de correction entendue ne justifie pas de conserver un '
                              'doute. En cas de clairance impossible à respecter, informer l’ATC et demander une '
                              'solution adaptée, sans accepter silencieusement.\n'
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
                              'Dans une correction de collationnement, « NÉGATIF, JE RÉPÈTE » '
                              '(NEGATIVE, I SAY AGAIN) annonce la version correcte qui suit ; '
                              '« RÉPÉTEZ » (SAY AGAIN) demande une répétition. Si la version '
                              'correcte est masquée, on sait qu’il y a un écart sans connaître sa résolution. '
                              'Noter séparément la dernière instruction confirmée et la modification à clarifier '
                              '; demander la partie manquante sans présenter la valeur rejetée comme confirmée. '
                              'La tenue de cette trace ne remplace pas le pilotage ni la prise en compte d’une '
                              'urgence réelle.',
                   'content_en': 'Training example, not complete phraseology: AER123 receives heading 270, '
                                 'maintain 3,000 ft, QNH 1016. Its readback incorrectly states 2,000 ft. The '
                                 'controller must correct the discrepancy; the pilot must understand and read '
                                 'back the correction. Not hearing a correction does not resolve an existing '
                                 'doubt. If unable to comply with a clearance, inform ATC and request a suitable '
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
                                 'as confirmed. Keeping this record does not replace aircraft control or '
                                 'responding to an actual emergency.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 090',
                   'tags': ['ATPL']},
                  {'concept_id': 'ATPL_090_001_C04',
                   'title': 'Distinguer les autorisations',
                   'title_en': 'Distinguish authorisations',
                   'content': 'Une autorisation de roulage vers un point d’attente ne constitue pas une '
                              'autorisation de traverser la piste. Une clairance d’approche ne constitue pas une '
                              'autorisation d’atterrir. Préparer le changement de fréquence, vérifier le canal '
                              'assigné et établir le contact requis. Si le contact échoue, appliquer les '
                              'procédures de communication et de panne pertinentes ; ne pas inventer une '
                              'nouvelle clairance. Le pilote reste responsable de la conduite sûre du vol.\n'
                              '\n'
                              '### Identifier une limite, une condition et une impossibilité\n'
                              "« Roulez point d'attente piste 18 » ne décrit pas une traversée ; « alignez-vous "
                              "et attendez » n'autorise pas le décollage. Lorsqu'une clairance conditionnelle "
                              'est utilisée selon les règles applicables, sa condition fait partie de son sens : '
                              'identifier le trafic concerné et conserver cette condition au collationnement. '
                              'Une condition non comprise ne doit pas devenir une autorisation '
                              'inconditionnelle.\n'
                              '\n'
                              '**Cas de contrainte :** une vitesse demandée est sous la vitesse minimale '
                              "applicable à la configuration donnée. Informer l'ATC avec UNABLE, la raison et "
                              'une valeur réalisable proposée ; ne pas accepter puis improviser une autre '
                              'vitesse en silence. Si un changement de canal échoue, rechercher le contact selon '
                              'les procédures prévues, en conservant la distinction entre communication et '
                              'clairance. La charge de travail ne justifie pas de transformer une supposition en '
                              'donnée confirmée.\n'
                              '\n'
                              '### Une demande reste une demande\n'
                              'Une consigne de l’exploitation ou une préférence du client peut conduire à '
                              'demander une autre route ; elle ne modifie pas la clairance ATC. De même, une '
                              'proposition de vitesse réalisable reste à traiter avec l’ATC : le fait de la '
                              'transmettre ne la rend pas assignée. Séparer ce qui est souhaité, faisable et '
                              'autorisé évite qu’une pression d’horaire devienne une permission supposée. Les '
                              'contraintes de sécurité et les procédures applicables restent à vérifier.\n'
                              '\n'
                              '**Format de travail :** 15 QCM de chapitre, quatre choix et une réponse correcte. '
                              'La matière 090 comporte 34 questions en 60 minutes dans le tableau EASA cité. Ce '
                              'chapitre ne couvre qu’une partie de la matière ; il ne constitue pas une épreuve '
                              'complète. Cadre EASA, même en anglais ou avec les unités US/britanniques.',
                   'content_en': 'Taxi clearance to a holding point is not clearance to cross the runway. '
                                 'Approach clearance is not landing clearance. Prepare a frequency change, '
                                 'verify the assigned channel and establish the required contact. If contact '
                                 'fails, apply the relevant communication and failure procedures; do not invent '
                                 'a new clearance. The pilot remains responsible for safe conduct of the '
                                 'flight.\n'
                                 '\n'
                                 '### Identify a limit, condition and inability\n'
                                 '“Taxi holding point runway 18” does not clear a crossing; “line up and wait” '
                                 'does not clear take-off. Where conditional clearance is used under applicable '
                                 'rules, the condition is part of its meaning: identify the relevant traffic and '
                                 'retain the condition in readback. An unclear condition must not become '
                                 'unconditional permission.\n'
                                 '\n'
                                 '**Constraint case:** an assigned speed is below the applicable minimum for the '
                                 'stated configuration. Report UNABLE, the reason and a proposed achievable '
                                 'value rather than accepting and silently using another speed. If a channel '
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
                                 'still need checking.\n'
                                 '\n'
                                 '**Practice format:** 15 chapter MCQs, four choices and one correct answer. '
                                 'Subject 090 has 34 questions in 60 minutes in the cited EASA table. This '
                                 'chapter covers only part of the subject and is not a full paper. EASA '
                                 'framework, including with English or US/British units.',
                   'difficulty': 'advanced',
                   'syllabus_reference': 'Appendix to AMC1 FCL.310; FCL.515(b); FCL.615(b) — 090',
                   'tags': ['ATPL']}],
     'questions': [{'concept_id': 'ATPL_090_001_C01',
                    'concept_title': 'Identifier le destinataire',
                    'level': 3,
                    'question': 'AER684 a quitté le cap 195 pour le cap 205 sur instruction ATC. Le message '
                                'suivant, clairement reçu, est « AER648, cap 225 ». Quel cap reste assigné à '
                                'AER684 ?',
                    'question_en': 'AER684 changed from heading 195 to 205 on ATC instruction. The next clearly '
                                   'received message is “AER648, heading 225”. Which heading remains assigned to '
                                   'AER684?',
                    'options': ['205, dernière instruction adressée à AER684',
                                '225, dernière valeur entendue sur la fréquence',
                                '225, après collationnement sous l’indicatif AER684',
                                '195, retour à l’instruction précédant le cap 205'],
                    'options_en': ['205, latest instruction addressed to AER684',
                                   '225, latest value heard on the frequency',
                                   '225, after reading back with callsign AER684',
                                   '195, reverting to the instruction preceding 205'],
                    'correct_answer': '205, dernière instruction adressée à AER684',
                    'explanation': '205 reste assigné : AER648 est un autre destinataire. Choisir 225 parce '
                                   'qu’il est récent confond fréquence et destinataire ; le collationner sous '
                                   'son propre indicatif ne transfère pas l’instruction. Revenir à 195 réactive '
                                   'une instruction déjà remplacée. Aucun nouveau cap pour AER684 ne figure dans '
                                   'ce message.',
                    'explanation_en': '205 remains assigned: AER648 is another addressee. Choosing 225 because '
                                      'it is recent confuses frequency with addressee; reading it back under '
                                      'your own callsign does not transfer the instruction. Reverting to 195 '
                                      'revives a superseded instruction. This message contains no new heading '
                                      'for AER684.',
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
                    'question': 'AER684 reçoit « cap 200, descendez [masqué], QNH 1006 ». Le briefing prévoyait '
                                '6 500 ft ; le trafic précédent a reçu 4 500 ft. Quel message restitue les '
                                'éléments connus sans inventer le niveau ?',
                    'question_en': 'AER684 receives “heading 200, descend [blocked], QNH 1006”. The briefing '
                                   'expected 6,500 ft; preceding traffic received 4,500 ft. Which message '
                                   'preserves known items without inventing the level?',
                    'options': ['Cap 200, descendons 6 500 ft, QNH 1006, AER684',
                                'Cap 200, descendons 4 500 ft, QNH 1006, AER684',
                                'Cap 200, descente commencée, répétez le niveau, QNH 1006, AER684',
                                'Cap 200, QNH 1006, répétez le niveau de descente, AER684'],
                    'options_en': ['Heading 200, descending 6,500 ft, QNH 1006, AER684',
                                   'Heading 200, descending 4,500 ft, QNH 1006, AER684',
                                   'Heading 200, descent started, say again level, QNH 1006, AER684',
                                   'Heading 200, QNH 1006, say again descent level, AER684'],
                    'correct_answer': 'Cap 200, QNH 1006, répétez le niveau de descente, AER684',
                    'explanation': 'Demander le niveau manquant permet de compléter le collationnement sans '
                                   'substituer une attente à une donnée. 6 500 ft vient du briefing, non de la '
                                   'clairance ; 4 500 ft appartient à un autre avion. Commencer une descente '
                                   'avec une limite inconnue ne résout pas cette absence. Le dossier ne permet '
                                   'pas de déterminer le niveau voulu.',
                    'explanation_en': 'Requesting the missing level allows readback to be completed without '
                                      'substituting an expectation for a received value. 6,500 ft comes from the '
                                      'briefing, not clearance; 4,500 ft belongs to another aircraft. Starting '
                                      'descent with an unknown limit does not resolve the omission. The intended '
                                      'level cannot be determined from this dossier.',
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
                    'question': 'AER684, autorisé au FL080, demande FL100. L’ATC répond STANDBY. AER648 est '
                                'ensuite autorisé au FL120. Quelle trace représente correctement la situation '
                                'd’AER684 ?',
                    'question_en': 'AER684, cleared at FL080, requests FL100. ATC replies STANDBY. AER648 is '
                                   'subsequently cleared to FL120. Which record correctly represents AER684’s '
                                   'situation?',
                    'options': ['FL120 autorisé ; FL100 remplacé par la séquence ATC',
                                'FL080 autorisé ; demande de FL100 considérée refusée',
                                'FL080 autorisé ; FL100 demandé, réponse en attente',
                                'FL100 autorisé ; FL080 devient le niveau précédent'],
                    'options_en': ['FL120 cleared; FL100 replaced by the ATC sequence',
                                   'FL080 cleared; FL100 request recorded as denied',
                                   'FL080 cleared; FL100 requested, response pending',
                                   'FL100 cleared; FL080 becomes the previous level'],
                    'correct_answer': 'FL080 autorisé ; FL100 demandé, réponse en attente',
                    'explanation': 'STANDBY laisse la demande en attente : FL080 reste l’instruction applicable. '
                                   'Inscrire FL100 comme autorisé confond demande et accord ; inscrire FL120 '
                                   'attribue la clairance d’AER648 au mauvais avion. Enregistrer un refus '
                                   'confond attente et réponse négative. Aucun délai automatique d’acceptation '
                                   'n’est établi.',
                    'explanation_en': 'STANDBY leaves the request pending: FL080 remains the applicable '
                                      'instruction. Recording FL100 as cleared confuses request with approval; '
                                      'recording FL120 assigns AER648’s clearance to the wrong aircraft. '
                                      'Recording denial confuses waiting with a negative response. No automatic '
                                      'acceptance delay is established.',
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
                    'question': 'Instruction : cap 230, maintenez 5 000 ft, QNH 1008, AER452. Quel '
                                'collationnement est complet et fidèle ?',
                    'question_en': 'Instruction: heading 230, maintain 5,000 ft, QNH 1008, AER452. Which '
                                   'readback is complete and accurate?',
                    'options': ['Cap 230, QNH 1008, AER452',
                                'Cap 230, maintenons 5 000 ft, QNH 1008, AER452',
                                'Cap 230, maintenons 5 000 ft, AER452',
                                'Cap 230, maintenons 5 000 ft, QNH 1018, AER452'],
                    'options_en': ['Heading 230, QNH 1008, AER452',
                                   'Heading 230, maintaining 5,000 ft, QNH 1008, AER452',
                                   'Heading 230, maintaining 5,000 ft, AER452',
                                   'Heading 230, maintaining 5,000 ft, QNH 1018, AER452'],
                    'correct_answer': 'Cap 230, maintenons 5 000 ft, QNH 1008, AER452',
                    'explanation': 'Comparer présence et valeur de chaque élément. Deux réponses omettent calage '
                                   'ou niveau ; une autre remplace 1008 par 1018. La bonne identification seule '
                                   'ne rend pas ces réponses complètes.',
                    'explanation_en': 'Check both presence and value of every item. Two replies omit setting or '
                                      'level; another substitutes 1018 for 1008. Correct identification alone '
                                      'does not make them complete.',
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
                    'question': 'Code assigné 4621. Le pilote sélectionne 4621 mais annonce 4612. Quel écart '
                                'reste à traiter ?',
                    'question_en': 'Assigned squawk 4621. The pilot selects 4621 but reads back 4612. What '
                                   'discrepancy remains?',
                    'options': ['Le code collationné doit être corrigé à 4621',
                                'Aucun puisque le code sélectionné est correct',
                                "Changer la sélection à 4612 pour l'accorder au message",
                                'Attendre le prochain contact pour répéter le code 4621'],
                    'options_en': ['The read-back code must be corrected to 4621',
                                   'None because the selected code is correct',
                                   'Select 4612 to match the reply',
                                   'Wait until the next contact to repeat squawk 4621'],
                    'correct_answer': 'Le code collationné doit être corrigé à 4621',
                    'explanation': 'Le réglage 4621 respecte l’instruction, mais l’ATC a entendu 4612 : corriger '
                                   'le collationnement maintenant. « Aucun écart » confond exécution et '
                                   'communication ; sélectionner 4612 alignerait l’action sur une erreur verbale '
                                   '; attendre le prochain contact laisse la boucle actuelle ouverte. Rien dans '
                                   'ce dossier n’établit une panne du transpondeur.',
                    'explanation_en': 'Selection 4621 matches the instruction, but ATC heard 4612: correct the '
                                      'readback now. “No discrepancy” confuses execution with communication; '
                                      'selecting 4612 would align the action with a verbal error; waiting for '
                                      'the next contact leaves the current loop open. This dossier does not '
                                      'establish transponder failure.',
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
                    'question': 'L’ATC assigne le canal 128.305 ; le pilote collationne 128.350 et l’a '
                                'présélectionné. Le transfert n’a pas encore eu lieu. Quelle suite ferme les '
                                'deux écarts ?',
                    'question_en': 'ATC assigns channel 128.305; the pilot reads back 128.350 and has '
                                   'preselected it. Transfer has not occurred yet. Which sequence closes both '
                                   'discrepancies?',
                    'options': ['Corriger la sélection à 128.305, puis transférer sans corriger la réponse',
                                'Répéter 128.350 pour confirmer la présélection, puis établir le contact',
                                'Collationner 128.305, puis transférer sur le canal déjà présélectionné',
                                'Corriger le collationnement et la sélection à 128.305, puis établir le contact'],
                    'options_en': ['Correct selection to 128.305, then transfer without correcting the reply',
                                   'Repeat 128.350 to confirm preselection, then establish contact',
                                   'Read back 128.305, then transfer on the already preselected channel',
                                   'Correct readback and selection to 128.305, then establish contact'],
                    'correct_answer': 'Corriger le collationnement et la sélection à 128.305, puis établir le '
                                      'contact',
                    'explanation': 'L’instruction fournit la référence : 128.305. Corriger seulement le réglage '
                                   'laisse l’ATC avec un collationnement erroné ; répéter 128.350 prend la '
                                   'présélection pour autorité ; corriger seulement la parole laisse un mauvais '
                                   'canal prêt à être activé. Après cohérence des deux traces, établir le '
                                   'contact requis. Le choix correct ne prouve pas encore que la liaison '
                                   'fonctionne.',
                    'explanation_en': 'The instruction supplies the reference: 128.305. Correcting selection '
                                      'alone leaves ATC with an incorrect readback; repeating 128.350 treats '
                                      'preselection as authority; correcting speech alone leaves the wrong '
                                      'channel ready for activation. Once both records agree, establish the '
                                      'required contact. Correct selection does not yet prove that communication '
                                      'works.',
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
                    'question': 'Au roulage, l’ATC dit « AER684, via B, maintenez avant piste 27 ». Le pilote '
                                'répond « via B, traversons 27, AER684 ». Il est encore avant le point d’attente '
                                '; aucun autre message ATC. Quelle suite rétablit le sens de l’instruction ?',
                    'question_en': 'While taxiing, ATC says “AER684, via B, hold short runway 27”. The pilot '
                                   'replies “via B, crossing 27, AER684”. The aircraft is still before the '
                                   'holding point; no further ATC message. Which sequence restores the '
                                   'instruction’s meaning?',
                    'options': ['Annoncer « alignons 27 » ; attendre sur la piste avant tout décollage',
                                'Répéter « via B, traversons 27 » ; entrer si aucune correction ne vient',
                                'Corriger « via B, maintenons avant 27 » ; respecter le point d’attente',
                                'Confirmer « piste 27 » ; poursuivre la traversée déjà collationnée'],
                    'options_en': ['Report “lining up 27”; wait on the runway before taking off',
                                   'Repeat “via B, crossing 27”; enter if no correction is heard',
                                   'Correct to “via B, holding short 27”; respect the holding point',
                                   'Confirm “runway 27”; continue the crossing already read back'],
                    'correct_answer': 'Corriger « via B, maintenons avant 27 » ; respecter le point d’attente',
                    'explanation': 'L’erreur porte sur l’action autorisée : maintien avant piste remplacé par '
                                   'traversée. Répéter seulement le numéro ne répare pas le verbe ; l’alignement '
                                   'est une autre entrée non autorisée ; le silence après une réponse erronée ne '
                                   'crée pas une permission. Corriger et respecter le point d’attente ferme la '
                                   'boucle sans empiéter sur la piste. Une éventuelle traversée exigerait une '
                                   'autorisation appropriée.',
                    'explanation_en': 'The error concerns the authorised action: hold short was replaced with '
                                      'crossing. Repeating the number alone does not repair the verb; line-up is '
                                      'another unauthorised entry; silence after an incorrect reply does not '
                                      'create permission. Correcting and respecting the holding point closes the '
                                      'loop without entering the runway. A later crossing would require '
                                      'appropriate clearance.',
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
                    'question': 'État initial AER684 : cap 095, 5 500 ft, 165 kt. L’ATC lui dit de monter à 6 '
                                '500 ft, puis donne cap 145 et 155 kt à AER648. AER684 demande direct LUMET ; '
                                'réponse STANDBY. L’ATC lui assigne ensuite cap 105. Quel état retenir ? LUMET '
                                'est un point fictif ; aucun autre changement.',
                    'question_en': 'Initial AER684 state: heading 095, 5,500 ft, 165 kt. ATC instructs it to '
                                   'climb to 6,500 ft, then assigns heading 145 and 155 kt to AER648. AER684 '
                                   'requests direct LUMET; reply STANDBY. ATC then assigns it heading 105. Which '
                                   'state applies? LUMET is fictional; no other amendments.',
                    'options': ['Direct LUMET / 6 500 ft / 165 kt ; cap 105 écarté',
                                'Cap 105 / 6 500 ft / 165 kt ; direct en attente',
                                'Cap 105 / 5 500 ft / 165 kt ; direct en attente',
                                'Cap 105 / 6 500 ft / 155 kt ; direct en attente'],
                    'options_en': ['Direct LUMET / 6,500 ft / 165 kt; heading 105 discarded',
                                   'Heading 105 / 6,500 ft / 165 kt; direct request pending',
                                   'Heading 105 / 5,500 ft / 165 kt; direct request pending',
                                   'Heading 105 / 6,500 ft / 155 kt; direct request pending'],
                    'correct_answer': 'Cap 105 / 6 500 ft / 165 kt ; direct en attente',
                    'explanation': 'Suivre chaque destinataire et chaque paramètre : AER684 reçoit 6 500 ft puis '
                                   'cap 105 ; sa vitesse 165 n’est pas modifiée. 5 500 omet la montée ; 155 '
                                   'importe la vitesse d’AER648 ; direct LUMET transforme une demande en '
                                   'clairance malgré STANDBY. Le tableau décrit les instructions, pas l’altitude '
                                   'déjà atteinte ni la trajectoire réelle.',
                    'explanation_en': 'Track addressee and parameter: AER684 receives 6,500 ft and then heading '
                                      '105; its speed 165 is unchanged. 5,500 misses the climb; 155 imports '
                                      'AER648’s speed; direct LUMET turns a request into clearance despite '
                                      'STANDBY. This record describes instructions, not the altitude already '
                                      'reached or actual flight path.',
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
                    'question': 'Dossier : l’ATC assigne cap 165, QNH 1020 et canal 134.080. Le pilote '
                                'collationne « QNH 1020, 134.080, AER684 ». Les sélecteurs affichent cap 165, '
                                'QNH 1020 et canal présélectionné 134.800. Quels écarts restent à fermer avant '
                                'transfert ?',
                    'question_en': 'Dossier: ATC assigns heading 165, QNH 1020 and channel 134.080. The pilot '
                                   'reads back “QNH 1020, 134.080, AER684”. Selectors show heading 165, QNH 1020 '
                                   'and preselected channel 134.800. Which discrepancies remain before transfer?',
                    'options': ['Cap omis dans la réponse ; canal incorrect au sélecteur',
                                'Cap omis dans la réponse ; canal incorrect dans la réponse',
                                'Cap correctement collationné ; canal incorrect au sélecteur',
                                'Cap omis dans la réponse ; canal validé par la réponse'],
                    'options_en': ['Heading omitted from reply; incorrect channel selection',
                                   'Heading omitted from reply; incorrect channel in reply',
                                   'Heading correctly read back; incorrect channel selection',
                                   'Heading omitted from reply; channel validated by reply'],
                    'correct_answer': 'Cap omis dans la réponse ; canal incorrect au sélecteur',
                    'explanation': 'Comparer séparément instruction/réponse et instruction/réglage. Le cap 165 '
                                   'est réglé mais absent de la réponse ; le canal est correctement répété, mais '
                                   '134.800 remplace 134.080 au sélecteur. Dire « canal incorrect dans la '
                                   'réponse » localise mal l’erreur ; dire « cap collationné » confond sélecteur '
                                   'et parole ; valider le canal par la seule réponse ignore le réglage. Le QNH '
                                   'ne présente aucun écart documenté.',
                    'explanation_en': 'Compare instruction/reply separately from instruction/selection. Heading '
                                      '165 is selected but missing from the reply; the channel was correctly '
                                      'repeated, but 134.800 replaces 134.080 on the selector. “Incorrect '
                                      'channel in reply” mislocates the error; “heading read back” confuses '
                                      'selection with speech; validating the channel from the reply alone '
                                      'ignores selection. No QNH discrepancy is documented.',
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
                    'question': 'Mise en situation de transport à la demande : un client insiste pour arriver '
                                'plus tôt. Dans la configuration imposée pour cet exercice, la vitesse minimale '
                                'est 142 kt ; l’ATC demande 135 kt pour séquencement. 145 kt est réalisable, '
                                'sans changement de configuration possible maintenant. Quel message distingue '
                                'contrainte et proposition ?',
                    'question_en': 'On-demand transport scenario: a customer presses for an earlier arrival. In '
                                   'the configuration fixed for this exercise, minimum speed is 142 kt; ATC '
                                   'requests 135 kt for sequencing. 145 kt is achievable, with no configuration '
                                   'change available now. Which message distinguishes constraint from proposal?',
                    'options': ['Maintenons 145, minimum 142 ; 145 accepté, AER684',
                                'Réduisons 135, minimum 142 ; demanderons 145 ensuite, AER684',
                                'ROGER 135, minimum 142 ; attendons vos instructions, AER684',
                                'UNABLE 135, minimum 142 ; demandons 145 kt, AER684'],
                    'options_en': ['Maintaining 145, minimum 142; 145 accepted, AER684',
                                   'Reducing 135, minimum 142; will request 145 later, AER684',
                                   'ROGER 135, minimum 142; awaiting instructions, AER684',
                                   'UNABLE 135, minimum 142; request 145 kt, AER684'],
                    'correct_answer': 'UNABLE 135, minimum 142 ; demandons 145 kt, AER684',
                    'explanation': '135 est inférieur au minimum fourni : annoncer UNABLE, donner la contrainte '
                                   'et proposer 145 permet à l’ATC de chercher une autre solution. « 145 accepté '
                                   '» transforme une proposition en accord ; « réduisons 135 » annonce une '
                                   'action incompatible avec la limite ; ROGER accuse réception sans exprimer '
                                   'clairement l’impossibilité ni résoudre l’instruction. 145 est faisable dans '
                                   'le dossier, pas encore assigné. Ni l’horaire ni cette proposition ne '
                                   'prouvent la compatibilité avec le trafic ; aucune urgence n’est décrite.',
                    'explanation_en': '135 is below the supplied minimum: stating UNABLE, giving the constraint '
                                      'and proposing 145 lets ATC seek another solution. “145 accepted” turns a '
                                      'proposal into agreement; “reducing 135” announces action incompatible '
                                      'with the limit; ROGER acknowledges receipt without clearly stating '
                                      'inability or resolving the instruction. 145 is feasible in this dossier, '
                                      'not yet assigned. Neither the schedule nor this proposal establishes '
                                      'traffic compatibility; no emergency is described.',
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
                    'question': 'Après votre collationnement « descendons 4 500 ft », l’ATC répond « négatif, je '
                                'répète, descendez [masqué] ». La fiche prévoyait 6 500 ft. Quelle conclusion et '
                                'quelle demande sont justifiées par le message reçu ?',
                    'question_en': 'After your readback “descending 4,500 ft”, ATC replies “negative, I say '
                                   'again, descend [blocked]”. The briefing expected 6,500 ft. Which conclusion '
                                   'and request are supported by the received message?',
                    'options': ['6 500 ft confirmé par le briefing ; collationner cette valeur',
                                'Descente annulée par « négatif » ; annoncer la fin de descente',
                                'Écart confirmé, niveau corrigé inconnu ; demander sa répétition',
                                '4 500 ft confirmé faute de remplacement ; annoncer la poursuite'],
                    'options_en': ['6,500 ft confirmed by the briefing; read back that value',
                                   'Descent cancelled by “negative”; report stopping descent',
                                   'Discrepancy confirmed, corrected level unknown; request repetition',
                                   '4,500 ft confirmed without replacement; report continuing'],
                    'correct_answer': 'Écart confirmé, niveau corrigé inconnu ; demander sa répétition',
                    'explanation': 'Le contrôleur corrige le collationnement et annonce une descente, mais le '
                                   'niveau est masqué. Le rejet invalide 4 500 comme valeur confirmée par cet '
                                   'échange ; le briefing ne fournit pas la correction ; « négatif » n’annule '
                                   'pas à lui seul toute descente alors que « descendez » est reçu. Demander le '
                                   'niveau manquant. Ce fragment ne permet ni de chiffrer le niveau corrigé ni '
                                   'de connaître la position verticale réelle.',
                    'explanation_en': 'The controller corrects the readback and states descent, but the level is '
                                      'blocked. Rejection prevents treating 4,500 as confirmed by this exchange; '
                                      'the briefing does not supply the correction; “negative” alone does not '
                                      'cancel all descent when “descend” was received. Request the missing '
                                      'level. This fragment establishes neither the corrected level nor the '
                                      'aircraft’s actual vertical position.',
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
                    'question': "Au point d'attente, autorisation « alignez-vous piste 32 et attendez ». Quelle "
                                'limite doit rester dans la réponse ?',
                    'question_en': 'At the holding point, clearance “line up runway 32 and wait”. Which limit '
                                   'must remain in the reply?',
                    'options': ['Traverser 32 vers la voie opposée',
                                'Attendre après alignement ; pas de décollage autorisé',
                                "Maintenir avant la piste malgré l'alignement demandé",
                                'Décoller après le précédent trafic sans autre instruction'],
                    'options_en': ['Cross 32 to the opposite taxiway',
                                   'Wait after line-up; no take-off clearance',
                                   'Hold short despite the line-up instruction',
                                   'Take off after preceding traffic without further instruction'],
                    'correct_answer': 'Attendre après alignement ; pas de décollage autorisé',
                    'explanation': 'Alignement, traversée et décollage sont des actions distinctes. « Attendez » '
                                   'limite l’autorisation à l’alignement suivi d’une attente : la traversée '
                                   'substitue une autre action, le maintien avant piste réduit à tort la portée '
                                   'comprise, et le passage du précédent trafic n’ajoute pas une autorisation de '
                                   'décoller. Cette lecture du message ne dispense pas de vérifier que l’action '
                                   'peut être exécutée en sécurité.',
                    'explanation_en': 'Line-up, crossing and take-off are distinct actions. “Wait” limits '
                                      'clearance to lining up and waiting: crossing substitutes another action, '
                                      'holding short incorrectly narrows the understood scope, and preceding '
                                      'traffic passing does not add take-off clearance. Understanding the '
                                      'message does not remove the need to check that the action can be executed '
                                      'safely.',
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
                    'question': "Clairance d'approche reçue ; plus tard « continuez l'approche ». Aucune "
                                "autorisation d'atterrir. Quel état inscrire ?",
                    'question_en': 'Approach clearance received; later “continue approach”. No landing '
                                   'clearance. Which state applies?',
                    'options': ['Approche autorisée, atterrissage encore non autorisé',
                                'Atterrissage autorisé par la deuxième transmission',
                                "Approche annulée en l'absence de clairance d'atterrir",
                                'Atterrissage autorisé si la piste est visuellement libre'],
                    'options_en': ['Approach cleared, landing not yet cleared',
                                   'Landing cleared by the second transmission',
                                   'Approach cancelled without landing clearance',
                                   'Landing cleared if runway visually clear'],
                    'correct_answer': 'Approche autorisée, atterrissage encore non autorisé',
                    'explanation': 'La clairance d’approche reste valable ; « continuez » n’accorde pas '
                                   'l’atterrissage distinct. Lui attribuer cette portée ajoute une autorisation '
                                   'absente ; annuler l’approche confond deux autorisations ; voir une piste '
                                   'libre ne remplace pas la clairance d’atterrir. La hauteur, la stabilisation '
                                   'et le trafic ne sont pas fournis : ce dossier ne tranche pas une décision '
                                   'réelle de poursuite ou de remise de gaz.',
                    'explanation_en': 'Approach clearance remains valid; “continue” does not grant separate '
                                      'landing clearance. Giving it that scope adds missing authorisation; '
                                      'cancelling the approach confuses two clearances; seeing an empty runway '
                                      'does not replace landing clearance. Height, stabilisation and traffic are '
                                      'not provided: this dossier cannot settle an actual continue-or-go-around '
                                      'decision.',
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
                    'question': 'Clairance conditionnelle correctement émise à AER684 : derrière le bimoteur en '
                                'courte finale, alignez-vous piste 24 derrière. Ce trafic est identifié sans '
                                'ambiguïté par le pilote et le contrôleur et sera le premier à passer devant '
                                'l’avion. Quel collationnement conserve action et condition ?',
                    'question_en': 'A conditional clearance is properly issued to AER684: behind the twin on '
                                   'short final, line up runway 24 behind. Pilot and controller unambiguously '
                                   'identify that traffic, which will be the first to pass in front of the '
                                   'aircraft. Which readback preserves action and condition?',
                    'options': ['Alignons piste 24, bimoteur en finale en vue, AER684',
                                'Derrière le bimoteur en finale, traversons 24 derrière, AER684',
                                'Derrière le bimoteur en finale, décollons 24 derrière, AER684',
                                'Derrière le bimoteur en finale, alignons 24 derrière, AER684'],
                    'options_en': ['Lining up runway 24, twin on final in sight, AER684',
                                   'Behind the twin on final, crossing 24 behind, AER684',
                                   'Behind the twin on final, taking off 24 behind, AER684',
                                   'Behind the twin on final, lining up 24 behind, AER684'],
                    'correct_answer': 'Derrière le bimoteur en finale, alignons 24 derrière, AER684',
                    'explanation': 'La bonne réponse conserve le trafic conditionnant, l’alignement et « '
                                   'derrière ». Signaler le trafic en vue sans conserver la condition ne dit pas '
                                   'que l’alignement attendra son passage ; traversée et décollage substituent '
                                   'chacun une autre action. La condition porte sur le trafic précisément '
                                   'identifié : voir un autre avion ne la remplit pas. Ce collationnement '
                                   'n’autorise pas un départ après alignement.',
                    'explanation_en': 'The correct reply retains the conditioning traffic, line-up and “behind”. '
                                      'Reporting traffic in sight without retaining the condition does not state '
                                      'that line-up will await its passage; crossing and take-off each '
                                      'substitute another action. The condition concerns the specifically '
                                      'identified traffic: seeing a different aircraft does not satisfy it. This '
                                      'readback does not clear departure after line-up.',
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
                    'question': 'Lire le journal radio en annexe : messages pédagogiques abrégés, aucun autre '
                                'amendement. À 10:45, quelle synthèse distingue les paramètres encore confirmés '
                                'et la correction à obtenir pour AER736 ? Il s’agit de reconstruire '
                                'l’instruction, pas de choisir une manœuvre à partir de la seule annexe.',
                    'question_en': 'Read the attached radio log: abbreviated training messages, no other '
                                   'amendments. At 10:45, which summary distinguishes still-confirmed parameters '
                                   'from the correction required for AER736? Reconstruct the instruction; do not '
                                   'select a manoeuvre from the annex alone.',
                    'options': ['Nouveau cap inconnu / 7 500 ft / 175 kt ; redemander le cap',
                                'Nouveau cap inconnu / 8 500 ft / 185 kt ; redemander le cap',
                                'Nouveau cap inconnu / 7 500 ft / 185 kt ; redemander le cap',
                                'Nouveau cap 095 / 7 500 ft / 185 kt ; confirmer le collationnement'],
                    'options_en': ['New heading unknown / 7,500 ft / 175 kt; request heading again',
                                   'New heading unknown / 8,500 ft / 185 kt; request heading again',
                                   'New heading unknown / 7,500 ft / 185 kt; request heading again',
                                   'New heading 095 / 7,500 ft / 185 kt; confirm the readback'],
                    'correct_answer': 'Nouveau cap inconnu / 7 500 ft / 185 kt ; redemander le cap',
                    'explanation': '10:42 remplace l’altitude initiale par 7 500 ft et donne cap 075. La vitesse '
                                   '175 à 10:43 concerne AER763 : AER736 garde 185. À 10:44 le nouveau cap est '
                                   'masqué ; le collationnement 095 est rejeté à 10:45 et la correction reste '
                                   'masquée. Donc nouvelle valeur inconnue, à redemander, sans effacer les '
                                   'paramètres confirmés. 095 transforme une réponse rejetée en instruction ; '
                                   '175 mélange les indicatifs ; 8 500 oublie la modification d’altitude. Le '
                                   'dernier cap entièrement reçu est 075, mais il ne fournit pas la valeur du '
                                   'nouvel amendement. L’annexe ne montre ni cap réel ni altitude atteinte.',
                    'explanation_en': '10:42 replaces the initial altitude with 7,500 ft and assigns heading '
                                      '075. Speed 175 at 10:43 addresses AER763: AER736 retains 185. At 10:44 '
                                      'the new heading is blocked; readback 095 is rejected at 10:45 and the '
                                      'correction remains blocked. The new value is therefore unknown and must '
                                      'be requested without erasing confirmed parameters. 095 turns a rejected '
                                      'reply into an instruction; 175 mixes callsigns; 8,500 misses the altitude '
                                      'amendment. The last fully received heading is 075, but it does not supply '
                                      'the new amendment’s value. The annex shows neither actual heading nor '
                                      'achieved altitude.',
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
