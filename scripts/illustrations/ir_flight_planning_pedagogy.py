"""IR 033: annexes of the questions, input data only."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def options(s, t, en):
    s.text(65, 205, t('Point actuel : 14:06 UTC · Utilisable : 73 L',
                      'Current point: 14:06 UTC · Usable: 73 L'), 23, CYAN)
    s.text(65, 238, t('Réserve finale à préserver à l’atterrissage : 29 L',
                      'Final reserve to protect at landing: 29 L'), 23, CYAN)
    xs = [65, 190, 365, 555, 755]
    for x, label in zip(xs, [t('Option', 'Option'), t('Distance', 'Distance'), 'GS', t('Débit', 'Flow'), t('Disponibilité', 'Availability')]):
        s.text(x, 284, label, 22, AMBER)
    rows = [('A', '90 NM', '100 kt', '48 L/h', t('Ouvert à l’arrivée', 'Open on arrival')),
            ('B', '76 NM', '114 kt', '48 L/h', t('Jusqu’à 14:45 inclus', 'Until 14:45 inclusive')),
            ('C', '70 NM', '120 kt', '48 L/h', t('Ouvert à l’arrivée', 'Open on arrival'))]
    for i, row in enumerate(rows):
        y = 330 + i * 66
        for x, value in zip(xs, row):
            s.text(x, y, value, 22, WHITE)
        s.line(65, y + 19, 1130, y + 19, '#304961', 1)
    s.text(65, 517, t('Approche séparée : ajouter 5 min et 8 L à chaque trajet.',
                      'Separate approach: add 5 min and 8 L to each route.'), 22, CYAN)
    s.text(65, 554, t('Autres contraintes vérifiées, sauf modification dans l’énoncé.',
                      'Other constraints checked, unless the question changes them.'), 21, MUTED)
    s.text(65, 590, t('Heure d’arrivée = ? · Marge à l’arrivée = ?',
                      'Arrival time = ? · Arrival surplus = ?'), 23, AMBER)


def log(s, t, en):
    s.text(65, 211, t('Avant roulage : 118 L utilisables', 'Before taxi: 118 L usable'), 23, CYAN)
    xs = [65, 350, 590, 815]
    for x, label in zip(xs, [t('Segment', 'Segment'), t('Distance', 'Distance'), 'GS', t('Débit', 'Flow')]):
        s.text(x, 263, label, 22, AMBER)
    for i, row in enumerate([('S1', '58 NM', '116 kt', '34 L/h'), ('S2', '81 NM', '108 kt', '36 L/h')]):
        for x, value in zip(xs, row):
            s.text(x, 308 + i*53, value, 23, WHITE)
    s.line(65, 385, 1130, 385, '#304961', 1)
    for x, label, value in [(65, t('Roulage', 'Taxi'), '4 L'), (305, t('Aléa', 'Contingency'), '9 L'),
                            (565, t('Dégagement', 'Alternate'), '23 L'), (850, t('Réserve finale', 'Final reserve'), '31 L')]:
        s.text(x, 431, label, 22, AMBER)
        s.text(x, 471, value, 24, WHITE)
    s.text(65, 524, t('S1 + S2 : trajet complet, approche comprise. Débits et GS constants.',
                      'S1 + S2: complete trip, approach included. Constant flows and GS.'), 22, CYAN)
    s.text(65, 578, t('Besoin total du plan = ? · Marge = ?',
                      'Total plan requirement = ? · Surplus = ?'), 25, AMBER)


if __name__ == '__main__':
    render('IR', 'IR_033_001_OPTIONS', ('Bilan IFR : trois terrains', 'IFR balance: three aerodromes'), options)
    render('IR', 'IR_033_001_LOG', ('Bilan IFR : journal de navigation', 'IFR balance: navigation log'), log)
