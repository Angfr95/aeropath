"""CPL professional contexts around the common radiotelephony syllabus."""
import json
from shared.content import ROOT
from shared.communications import build as build_common

def build():
    build_common('CPL')
    path = ROOT / 'content/fr/cpl/communications/CPL_090_001_application.json'
    data = json.loads(path.read_text(encoding='utf-8'))
    concept = data['concepts'][3]
    fr = ('### Mise en situation CPL : le client est pressé\n'
          'Vous préparez un vol de transport à la demande. Au parking, pour gagner du '
          'temps, le client vous demande de décoller depuis une autre intersection. Or '
          'vous avez calculé vos performances pour le départ prévu, et les distances '
          'disponibles ne sont pas les mêmes d’une intersection à l’autre. Commencez '
          'donc par refaire le calcul avec les distances de cette intersection. S’il '
          'vous faut du temps, restez au parking et dites-le au contrôle. Si le '
          'décollage est possible, demandez l’intersection au contrôle, collationnez '
          'sa réponse, puis roulez. Vous pouvez prévenir le contrôle dès maintenant, '
          'mais son accord ne dit rien de vos performances. Et dire oui au client '
          'avant d’avoir calculé, c’est décider à l’envers.\n'
          '\n'
          'La règle est la même ensuite : un point d’attente à ne pas franchir ou une '
          'vitesse minimale ne changent pas parce que le client est pressé. Quand '
          'plusieurs messages se suivent, notez ce qui est confirmé et faites répéter '
          'ce qui manque. Un collationnement exact prouve que vous avez bien entendu, '
          'pas que l’avion peut faire ce qu’on lui demande.\n'
          '\n')
    en = ('### CPL scenario: the customer is in a hurry\n'
          'You are preparing an on-demand transport flight. At the parking stand, to '
          'save time, the customer asks you to take off from another intersection. But '
          'you calculated your performance for the planned departure, and the '
          'distances available are not the same from one intersection to another. So '
          'start by redoing the calculation with the distances for this intersection. '
          'If you need time, stay on the stand and tell ATC. If the take-off is '
          'possible, ask ATC for the intersection, read back the reply, then taxi. You '
          'can warn ATC straight away, but their agreement says nothing about your '
          'performance. And saying yes to the customer before calculating is deciding '
          'the wrong way round.\n'
          '\n'
          'The same rule applies afterwards: a holding point you must not cross or a '
          'minimum speed does not change because the customer is in a hurry. When '
          'several messages follow one another, write down what is confirmed and ask '
          'for what is missing to be repeated. A correct readback proves that you '
          'heard correctly, not that the aircraft can do what is asked.\n'
          '\n')
    concept['content'] = concept['content'].replace('**Format de travail :**', fr+'**Format de travail :**')
    concept['content_en'] = concept['content_en'].replace('**Practice format:**', en+'**Practice format:**')
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
