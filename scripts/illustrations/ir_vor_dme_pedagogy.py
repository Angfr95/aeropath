"""IR 062: annex of the DME question, input data only."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def triangle(s,t,en):
    # Orthogonal legs; scale intentionally schematic, as the caption states.
    s.line(170,505,795,505,WHITE,3);s.line(795,505,795,285,AMBER,3)
    s.line(170,505,795,285,CYAN,3);s.rect(775,485,20,20,'none',WHITE)
    s.circle(170,505,8,CYAN);s.plane(795,258,.27,90)
    s.text(65,213,t('Modèle local · Altitudes géométriques · Même référence',
                    'Local model · Geometric altitudes · Common reference'),22,MUTED)
    s.text(100,550,t('Station','Station'),23,CYAN)
    s.text(460,550,'d = ?',25,WHITE,anchor='middle')
    s.text(405,365,t('s = 2,6 NM','s = 2.6 NM'),26,CYAN)
    s.text(838,282,t('Avion : 6 876 ft','Aircraft: 6,876 ft'),21,WHITE)
    s.text(838,315,'AMSL',21,WHITE)
    s.text(65,587,t('Station : 800 ft AMSL · 1 NM = 6 076 ft',
                    'Station: 800 ft AMSL · 1 NM = 6,076 ft'),22,MUTED)
    s.text(835,435,'h = ?',25,AMBER)


if __name__=='__main__':
    render('IR','IR_062_001_EXERCISE',('DME : reconstruire la distance','DME: reconstruct the distance'),triangle)
