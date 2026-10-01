"""Coordinate and weather inputs for an independent two-leg navigation exercise."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def route_log(s, t, en):
    # North-up schematic. No calculated distance, correction or ETA is shown.
    s.arrow(145, 385, 145, 257, CYAN, 3)
    s.arrow(145, 257, 500, 257, AMBER, 3)
    for x,y,name in [(145,385,'A'),(145,257,'B'),(500,257,'C')]:
        s.circle(x,y,6,WHITE)
        if name == 'C':
            s.text(x,y+35,name,23,WHITE,anchor='middle')
        else:
            s.text(x-28,y+7,name,23,WHITE)
    s.text(210, 240,t('Parallèle BC : d = ?', 'Parallel BC: d = ?'),21,AMBER)
    s.text(175, 337,t('Méridien AB', 'Meridian AB'),21,CYAN)
    s.text(175, 367,'d = ?',21,CYAN)
    s.arrow(75,280,75,215,MUTED,2)
    s.text(75,202,'N',18,MUTED,anchor='middle')
    s.text(585,211,t('Coordonnées du dossier fictif', 'Fictional dossier coordinates'),23,CYAN)
    for i,label in enumerate(['A   51°10′ N   008°20′ W','B   52°00′ N   008°20′ W','C   52°00′ N   004°50′ W']):
        s.text(585,256+i*44,label,24,WHITE)
    s.text(585,389,'cos 52° = 0.6157',23,AMBER)
    s.line(65,413,1130,413,'#304961',1)
    s.text(65,447,t('TAS : 170 kt · Vent initial provenant du 270° vrai / 20 kt',
                      'TAS: 170 kt · Initial wind from 270° true / 20 kt'),23,WHITE)
    s.text(65,483,t('Déclinaison fictive : 6° Ouest sur les deux branches',
                      'Fictional variation: 6° west on both legs'),22,WHITE)
    s.text(65,520,t('Départ A : 12 novembre 2026, 23:22 UTC',
                      'Depart A: 12 November 2026, 23:22 UTC'),23,AMBER)
    s.text(65,556,t('Passage par B imposé · Sans délai, montée ou descente à ajouter',
                      'B required · No delay, climb or descent time to add'),21,MUTED)
    s.text(65,597,t('Caps = ?     Vitesses sol = ?     Arrivée UTC à C = ?',
                      'Headings = ?     Groundspeeds = ?     UTC arrival at C = ?'),22,CYAN)


if __name__ == '__main__':
    render('ATPL','ATPL_061_001_ROUTE_LOG',
           ('Navigation : des coordonnées à l’horaire','Navigation: coordinates to arrival time'),route_log)
