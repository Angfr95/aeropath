"""Independent pressure-state dossier; differential results are deliberately unknown."""
from licence_diagrams import render
from svg_common import CYAN,AMBER,WHITE,MUTED


def pressure_states(s,t,en):
    s.text(65,212,t('Dossier fictif · Pressions absolues en kPa',
                    'Fictional dossier · Absolute pressures in kPa'),24,CYAN)
    s.text(65,249,t('Limites incluses : p cabine ≥ 73 kPa ; Δp ≤ 48 kPa',
                    'Inclusive limits: cabin p ≥ 73 kPa; Δp ≤ 48 kPa'),22,AMBER)
    xs=[65,185,340,650,865,1070]
    headers=[t('État','State'),t('Temps','Time'),t('Avion','Aircraft'),t('p cabine','Cabin p'),t('p ext.','Outside p'),'Δp']
    for x,label in zip(xs,headers):s.text(x,300,label,21,CYAN)
    rows=[['A','0 min',t('Montée','Climbing'),'79','39','?'],
          ['B','3 min',t('Montée','Climbing'),'79','33','?'],
          ['C','6 min',t('Palier','Level'),'76','28','?'],
          ['D','8 min',t('Palier','Level'),'72','28','?']]
    for i,row in enumerate(rows):
        y=353+i*54
        for x,value in zip(xs,row):s.text(x,y,value,24,WHITE)
        s.line(65,y+16,1130,y+16,'#304961',1)
    s.text(65,572,t('Vérifier chaque état et les tendances entre états.',
                    'Check each state and the trends between states.'),22,MUTED)
    s.text(65,605,t('Les relevés ne désignent pas la cause d’une anomalie.',
                    'The samples do not identify the cause of an abnormality.'),20,MUTED)


if __name__=='__main__':
    render('ATPL','ATPL_021_002_PRESSURE_STATES',('Cabine : comparer les états','Cabin: compare the states'),pressure_states)
