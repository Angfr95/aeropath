"""IR minimum-level exercise: supplied obstacle positions and elevations."""
import math
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def obstacles(s,t,en):
    cx,cy,scale=360,385,22
    s.circle(cx,cy,8*scale,'none',CYAN,2)
    s.circle(cx,cy,5,WHITE,WHITE)
    s.text(cx-25,cy+28,'E',23,WHITE)
    s.line(cx,cy,cx,cy-8*scale,MUTED,1,True)
    s.text(cx-72,cy-100,'8 km',23,CYAN)
    points=[('A',0,-3,12),('B',7.4,0,-30),('C',9.2/math.sqrt(2),9.2/math.sqrt(2),12)]
    for name,dx,dy,shift in points:
        x,y=cx+scale*dx,cy+scale*dy
        s.circle(x,y,6,AMBER,AMBER)
        s.text(x+shift,y-12,name,24,AMBER)
    s.text(70,588,t('E : position estimée · Vue horizontale',
                    'E: estimated position · Horizontal view'),21,MUTED)
    for x,value in zip([650,765,925],[t('Point','Point'),t('Depuis E','From E'),'AMSL']):
        s.text(x,246,value,21,CYAN)
    rows=[('A','3 km',t('2 670 ft','2,670 ft')),('B',t('7,4 km','7.4 km'),t('3 150 ft','3,150 ft')),('C',t('9,2 km','9.2 km'),t('4 680 ft','4,680 ft'))]
    for i,row in enumerate(rows):
        y=310+i*63
        for x,value in zip([650,765,925],row):s.text(x,y,value,22,WHITE)
    s.text(650,509,t('Altitudes des sommets.', 'Obstacle top elevations.'),22,MUTED)
    s.text(650,550,t('Plancher résultant = ?', 'Resulting floor = ?'),25,AMBER)


def route(s,t,en):
    s.text(65,211,t('Avion entre T et R · Espace contrôlé',
                    'Aircraft between T and R · Controlled airspace'),22,CYAN)
    xs=[65,335,760]
    for x,value in zip(xs,[t('Phase','Phase'),t('Document / information','Document / information'),t('Donnée fournie','Supplied input')]):
        s.text(x,268,value,22,AMBER)
    rows=[(t('Route T–R','Route T–R'),t('Minimum établi','Established minimum'),t('5 700 ft AMSL','5,700 ft AMSL')),
          (t('Vol actuel','Current flight'),t('Clairance reçue','Received clearance'),t('Maintenir 6 000 ft','Maintain 6,000 ft')),
          (t('Approche R–F','Approach R–F'),t('Altitude publiée du segment','Published segment altitude'),t('3 100 ft AMSL','3,100 ft AMSL')),
          (t('Approche R–F','Approach R–F'),t('Clairance d’approche','Approach clearance'),t('Non reçue','Not received'))]
    for i,row in enumerate(rows):
        y=320+i*59
        for x,value in zip(xs,row):s.text(x,y,value,22,WHITE)
        s.line(65,y+17,1130,y+17,'#304961',1)
    s.text(65,553,t('Approche préparée · Référence AMSL commune · Hors urgence',
                    'Approach briefed · Common AMSL reference · No emergency'),22,MUTED)
    s.text(65,595,t('Altitude autorisée maintenant = ? · Conditions de la suite = ?',
                    'Altitude permitted now = ? · Conditions for continuation = ?'),22,AMBER)


if __name__=='__main__':
    render('IR','IR_010_001_OBSTACLES',('IFR : obstacles autour de la position','IFR: obstacles around the position'),obstacles)
    render('IR','IR_010_001_ROUTE',('IFR : route, approche et clairance','IFR: route, approach and clearance'),route)
