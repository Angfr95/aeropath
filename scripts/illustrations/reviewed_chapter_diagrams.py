"""Annexes shown inside questions: sensor network, routes out of icing, loading envelope."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED, PURPLE


def sensors(s,t,en):
    s.text(65,214,t('Deux réseaux de pression distincts','Two separate pressure networks'),23,CYAN)
    # Tables plus explicit lines avoid ambiguous crossing junctions.
    for x,label in [(130,t('Affichage','Display')),(470,t('Pression totale','Total pressure')),(820,t('Pression statique','Static pressure'))]:s.text(x,266,label,22,AMBER)
    for i,(a,pt,ps) in enumerate([('X','Pt1','Ps1'),('Y','Pt1','Ps2'),('Z','Pt2','Ps2')]):
        y=318+i*72
        s.rect(100,y-30,180,52,'#1c344b',CYAN,8);s.text(190,y+5,a,25,WHITE,anchor='middle')
        s.text(550,y+5,pt,25,CYAN,anchor='middle');s.text(900,y+5,ps,25,PURPLE,anchor='middle')
        s.arrow(490,y-10,290,y-10,CYAN,2);s.line(850,y-5,730,y-5,PURPLE,2);s.line(730,y-5,730,y+12,PURPLE,2);s.arrow(730,y+12,290,y+12,PURPLE,2)
    s.wrap(65,551,t('Pt : pression totale · Ps : pression statique','Pt: total pressure · Ps: static pressure'),1050,22,MUTED,line=30)


def icing(s,t,en):
    s.text(65,214,t('Vous pouvez consommer au plus 8 kg','You may burn 8 kg at most'),23,CYAN)
    headers=[t('Option','Option'),'NM','GS (kt)',t('Altitude / minimum (ft)','Altitude / minimum (ft)'),t('Carburant (kg)','Fuel (kg)')]
    xs=[65,215,365,550,930]
    for x,txt in zip(xs,headers):s.text(x,267,txt,20,AMBER)
    for i,row in enumerate([['A','12','120','6 500 / 7 000','—'],['B','21','140','8 000 / 7 000','7'],['C','16','120','8 000 / 7 000','10']]):
        y=325+i*65
        for x,txt in zip(xs,row):s.text(x,y,txt,24,WHITE)
        s.line(65,y+20,1120,y+20,'#304961',1)


def envelope(s,t,en):
    # Numerically scaled axes. No quiz answer points appear in the prompt diagram.
    s.parts=[part.replace('Schéma non à l’échelle','Axes gradués').replace('Diagram not to scale','Scaled axes') for part in s.parts]
    x=lambda pct:130+(pct-10)*20
    y=lambda mass:540-(mass-8000)*.065
    s.text(65,211,t('Les limites font partie de la zone admise','The limits belong to the permitted region'),23,CYAN)
    for mass in [8000,9000,10000,11000,12000]:
        s.line(130,y(mass),830,y(mass),'#304961',1)
        s.text(116,y(mass)+6,t(f'{mass:,}'.replace(',',' '),f'{mass:,}'),17,MUTED,anchor='end')
    for pct in range(10,46,5):
        s.line(x(pct),270,x(pct),540,'#304961',1);s.text(x(pct),566,str(pct),18,MUTED,anchor='middle')
    s.path(f'M{x(15)} {y(8000)}L{x(25)} {y(12000)}L{x(35)} {y(12000)}L{x(35)} {y(8000)}Z','#234553',CYAN,3)
    s.text(485,413,t('Zone admise','Permitted region'),22,WHITE,anchor='middle')
    s.text(65,247,t('Masse (kg)','Mass (kg)'),18,AMBER)
    s.text(500,603,t('Centrage (%MAC)','CG (%MAC)'),20,AMBER,anchor='middle')
    s.wrap(865,294,t('Limite avant : 15 % à 8\u00a0000\u00a0kg, 25 % à 12\u00a0000\u00a0kg, en ligne droite entre les deux.',
                    'Forward limit: 15% at 8,000\u00a0kg, 25% at 12,000\u00a0kg, a straight line between them.'),260,20,WHITE,line=29)
    s.wrap(865,450,t('Limite arrière : 35 %, à toutes les masses.',
                    'Aft limit: 35%, at every mass.'),260,20,AMBER,line=29)


if __name__=='__main__':
    render('CPL','CPL_022_001_NETWORK',('Capteurs : suivre chaque source','Sensors: trace each source'),sensors)
    render('IR','IR_050_001_EXITS',('Givrage : trois routes de sortie','Icing: three routes out'),icing)
    render('ATPL','ATPL_031_001_ENVELOPE',('Masse et centrage : lire l’enveloppe','Mass and balance: read the envelope'),envelope)
