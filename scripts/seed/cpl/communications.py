"""CPL professional contexts around the common radiotelephony syllabus."""
import json
from shared.content import ROOT
from shared.communications import build as build_common

def build():
    build_common('CPL')
    path = ROOT / 'content/fr/cpl/communications/CPL_090_001_application.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    concept = data['concepts'][3]
    fr = ('### Mise en situation CPL : préserver les barrières sous pression d’horaire\n'
          'Exemple guidé, sans urgence : pendant la préparation au parking d’un vol de transport à la demande, '
          'le client demande un départ depuis une autre intersection pour gagner du temps. Le dossier de performances '
          'a été préparé pour le départ prévu, pas pour cette intersection. La demande du client n’établit ni la '
          'faisabilité ni l’autorisation ATC. Première barrière : refaire la vérification avec les données applicables ; '
          'si elle ne peut pas être terminée, rester à l’emplacement sûr et demander du temps. Une fois l’option '
          'vérifiée, demander une instruction adaptée et la collationner avant exécution. Demander tout de suite '
          'une nouvelle clairance pourrait préparer la coordination, mais ne remplace pas la vérification de performances. '
          'Accepter d’abord pour préserver l’horaire inverse ces barrières.\n\n'
          'Transférer ensuite ce raisonnement aux Q7 et Q10 : une limite de roulage et une limite de configuration '
          'ne disparaissent pas avec la pression commerciale. Dans le dossier radio Q15, protéger le suivi des '
          'instructions malgré les messages successifs. Justifier ce qui est confirmé et ce qui manque ; ne pas '
          'déduire la sécurité du vol de la seule qualité du collationnement.\n\n')
    en = ('### CPL scenario: preserve barriers under schedule pressure\n'
          'Guided example, with no emergency: during preparation at the parking stand for an on-demand transport flight, '
          'the customer requests departure from another intersection to save time. Performance planning covers the '
          'planned departure, not that intersection. The customer’s request establishes neither feasibility nor ATC '
          'authorisation. First barrier: repeat the check using applicable data; if it cannot be completed, remain '
          'at the safe location and request time. Once the option is verified, request an appropriate instruction '
          'and read it back before execution. Requesting a revised clearance immediately could prepare coordination, '
          'but does not replace the performance check. Accepting first to protect the schedule reverses these barriers.\n\n'
          'Transfer this reasoning to Q7 and Q10: a taxi limit and a configuration limit do not disappear under '
          'commercial pressure. In radio dossier Q15, protect instruction tracking through successive messages. '
          'Justify what is confirmed and what is missing; do not infer flight safety from readback quality alone.\n\n')
    concept['content'] = concept['content'].replace('**Format de travail :**', fr+'**Format de travail :**')
    concept['content_en'] = concept['content_en'].replace('**Practice format:**', en+'**Practice format:**')
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
