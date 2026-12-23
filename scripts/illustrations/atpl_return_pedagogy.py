"""ATPL 033: annex of the return questions, input data only."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def revised_route(s, t, en):
    s.text(65, 208, t('Route A–B : 840 NM · Position actuelle P',
                      'Route A–B: 840 NM · Current position P'), 24, CYAN)
    s.line(120, 288, 1080, 288, WHITE, 3)
    for x, name in [(120, 'A'), (360, 'P'), (1080, 'B')]:
        s.circle(x, 288, 7, CYAN)
        s.text(x, 324, name, 24, WHITE, anchor='middle')
    s.text(240, 267, '210 NM', 22, AMBER, anchor='middle')
    s.text(720, 267, 'PB = ?', 22, AMBER, anchor='middle')
    s.text(65, 365, t('AP déjà volé : 210 kt sol ; 231 kg/h',
                      'AP already flown: 210 kt GS; 231 kg/h'), 22, MUTED)
    s.text(65, 403, t('Après révision du vent :', 'After wind revision:'), 22, CYAN)
    s.text(95, 440, t('Vers A : 245 kt sol ; 294 kg/h',
                      'Towards A: 245 kt GS; 294 kg/h'), 23, WHITE)
    s.text(650, 440, t('Vers B : 175 kt sol ; 280 kg/h',
                       'Towards B: 175 kt GS; 280 kg/h'), 23, WHITE)
    s.text(65, 486, t('À P : 1 092 kg mesurés à bord, dont 252 kg de réserve protégée.',
                      'At P: 1,092 kg measured aboard, including 252 kg of protected reserve.'), 22, AMBER)
    s.text(65, 529, t('Vitesses et débits futurs constants sur chaque trajet.',
                      'Future speeds and flows constant on each trip.'), 21, MUTED)
    s.text(65, 561, t('Sans virage, montée, descente ni autre allocation à ajouter.',
                      'No turn, climb, descent or other allocation to add.'), 21, MUTED)


if __name__ == '__main__':
    render('ATPL', 'ATPL_033_001_REVISED_ROUTE',
           ('Route : réviser temps et carburant', 'Route: revise time and fuel'), revised_route)
