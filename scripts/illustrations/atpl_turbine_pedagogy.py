"""ATPL 021 independent start sequence; no diagnostic or elapsed-time answer."""
from licence_diagrams import render
from svg_common import CYAN,AMBER,WHITE,MUTED


def start_log(s,t,en):
    s.text(65,213,t('Simulateur fictif · Origine des temps : admission carburant',
                    'Fictional simulator · Time origin: fuel admission'),23,CYAN)
    s.text(65,248,t('Évolution linéaire entre les relevés fournis',
                    'Linear evolution between the supplied samples'),20,MUTED)
    xs=[75,315,565,865]
    for x,h in zip(xs,[t('Temps','Time'),'N2',t('Température','Temperature'),t('Allumage','Light-up')]):
        s.text(x,297,h,23,AMBER)
    rows=[('0 s','18 %','210 °C',t('Non constaté','Not observed')),
          ('8 s','32 %','610 °C',t('Constaté','Observed')),
          ('16 s','32 %','615 °C',t('Maintenu','Sustained')),
          ('24 s','32 %','615 °C',t('Maintenu','Sustained'))]
    for i,row in enumerate(rows):
        y=348+i*55
        for x,value in zip(xs,row):s.text(x,y,value,24,WHITE)
        s.line(65,y+14,1130,y+14,'#304961',1)
    s.text(65,570,t('Durée sans augmentation = ? · Critère satisfait = ?',
                    'Time without increase = ? · Criterion met = ?'),23,AMBER)
    s.text(65,605,t('Utiliser les critères du dossier ; aucune limite d’avion réel.',
                    'Use the dossier criteria; no real-aircraft limits.'),19,MUTED)


if __name__=='__main__':
    render('ATPL','ATPL_021_001_START_LOG',('Démarrage : lire la séquence','Engine start: read the sequence'),start_log)
