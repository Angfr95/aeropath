"""Independent air-data inputs, with no calculated speed or limit result."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def air_data(s, t, en):
    s.text(65, 212, t('Corrections locales arrondies', 'Rounded local corrections'), 24, CYAN)
    rows = [
        ('IAS', t('253,5 kt', '253.5 kt')),
        (t('Correction IAS → CAS', 'IAS → CAS correction'), '+6 kt'),
        (t('Correction CAS → EAS', 'CAS → EAS correction'), t('−7,5 kt', '−7.5 kt')),
        (t('Densité relative σ = ρ / ρ₀', 'Density ratio σ = ρ / ρ₀'), t('0,49', '0.49')),
        (t('Vitesse locale du son', 'Local speed of sound'), '576 kt'),
        (t('Limites fournies', 'Supplied limits'), t('VMO 265 kt IAS  /  MMO 0,62', 'VMO 265 kt IAS  /  MMO 0.62')),
    ]
    for i, (label, value) in enumerate(rows):
        y = 270 + i * 45
        s.text(65, y, label, 23, WHITE)
        s.text(665, y, value, 23, AMBER)
        s.line(65, y + 12, 1130, y + 12, '#304961', 1)
    s.text(65, 553, 'CAS = ?     EAS = ?     TAS = ?     Mach = ?', 24, CYAN)
    s.text(65, 597, t('Corrections valides uniquement au point indiqué.',
                      'Corrections valid only at the specified point.'), 21, MUTED)


if __name__ == '__main__':
    render('ATPL', 'ATPL_022_001_AIR_DATA',
           ('Vitesses : exploiter les données', 'Airspeeds: interpret the data'), air_data)
