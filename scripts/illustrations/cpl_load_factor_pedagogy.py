"""CPL 081 independent mass/bank exercise inputs."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def mass_bank(s,t,en):
    s.text(65,213,t('Même avion · Configuration, densité et convention de vitesse inchangées',
                    'Same aircraft · Unchanged configuration, density and speed convention'),22,CYAN)
    xs=[65,465,835]
    for x,label in zip(xs,[t('Donnée','Input'),t('Référence','Reference'),t('Nouvel état','New state')]):
        s.text(x,273,label,24,AMBER)
    rows=[(t('Masse','Mass'),t('1 150 kg','1,150 kg'),t('1 380 kg','1,380 kg')),
          (t('Situation','Condition'),'1 g',t('Virage en palier','Level turn')),
          (t('Inclinaison','Bank'),'0°',t('36,9°','36.9°')),
          (t('Cosinus fourni','Supplied cosine'),'1',t('0,80','0.80')),
          (t('Vitesse de décrochage','Stall speed'),'54 kt','?')]
    for i,row in enumerate(rows):
        y=326+i*43
        for x,value in zip(xs,row):s.text(x,y,value,22,WHITE)
    s.line(65,519,1130,519,'#304961',1)
    s.text(65,556,t('Virage coordonné et stabilisé · Données fictives',
                    'Steady coordinated turn · Fictional data'),23,MUTED)
    s.text(65,596,t('Facteur de charge = ? · Vs nouvelle = ?',
                    'Load factor = ? · New Vs = ?'),24,AMBER)


if __name__=='__main__':
    render('CPL','CPL_081_001_MASS_BANK',('Virage : masse et inclinaison','Turn: mass and bank'),mass_bank)
