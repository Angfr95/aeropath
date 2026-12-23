"""Independent pressure-state dossier; differential results are deliberately unknown."""
from licence_diagrams import render
from svg_common import CYAN,AMBER,WHITE


def pressure_states(s,t,en):
    s.text(65,212,t('Pressions absolues en kPa','Absolute pressures in kPa'),24,CYAN)
    s.text(65,249,t('Limites incluses : p cabine ≥ 73 kPa ; Δp ≤ 48 kPa',
                    'Inclusive limits: cabin p ≥ 73 kPa; Δp ≤ 48 kPa'),22,AMBER)
    xs=[65,185,340,650,865,1070]
    headers=[t('État','State'),t('Temps','Time'),t('Avion','Aircraft'),t('p cabine','Cabin p'),t('p ext.','Outside p'),'Δp']
    for x,label in zip(xs,headers):s.text(x,300,label,21,CYAN)
    rows=[['1','0 min',t('Montée','Climbing'),'79','39','?'],
          ['2','3 min',t('Montée','Climbing'),'79','33','?'],
          ['3','6 min',t('Palier','Level'),'76','28','?'],
          ['4','8 min',t('Palier','Level'),'72','28','?']]
    for i,row in enumerate(rows):
        y=353+i*54
        for x,value in zip(xs,row):s.text(x,y,value,24,WHITE)
        s.line(65,y+16,1130,y+16,'#304961',1)


if __name__=='__main__':
    render('ATPL','ATPL_021_002_PRESSURE_STATES',('Cabine : comparer les états','Cabin: compare the states'),pressure_states)
