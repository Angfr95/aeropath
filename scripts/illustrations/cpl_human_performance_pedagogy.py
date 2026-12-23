"""CPL TEM exercise chronology: observations without causal labels or answers."""
from licence_diagrams import render
from svg_common import AMBER, WHITE, MUTED


def timeline(s,t,en):
    rows=[('16:18','Changement de piste annoncé pendant la préparation d’arrivée.',
           'Runway change announced during arrival preparation.'),
          ('16:19','Checklist d’approche interrompue par un appel ATC.',
           'Approach checklist interrupted by an ATC call.'),
          ('16:20','Reprise à l’item suivant ; item interrompu non vérifié.',
           'Resumed at the next item; interrupted item not checked.'),
          ('16:21','Point briefé atteint : vitesse hors plage, configuration incomplète.',
           'Briefed point reached: speed outside band, configuration incomplete.')]
    for i,(time,fr,eng) in enumerate(rows):
        y=232+i*83
        s.text(65,y,time,25,AMBER)
        s.text(180,y,t(fr,eng),22,WHITE)
        s.line(65,y+27,1130,y+27,'#304961',1)
    s.text(65,552,t('Les modes et paramètres ne sont pas enregistrés en continu.',
                    'Modes and parameters were not recorded continuously.'),22,MUTED)


if __name__=='__main__':
    render('CPL','CPL_040_001_TIMELINE',('Chronologie d’une arrivée','Timeline of an arrival'),timeline)
