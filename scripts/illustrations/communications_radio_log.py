"""Shared 090 course drawing and independent exercise radio log."""
from licence_diagrams import render
from communications_diagram import draw as course
from svg_common import CYAN, AMBER, WHITE, MUTED


def radio_log(s,t,en):
    s.text(65,209,t('AER736 · Journal reçu · Aucun autre amendement',
                    'AER736 · Received log · No other amendments'),24,CYAN)
    s.text(65,242,t('Transcriptions abrégées ; [masqué] = information non reçue',
                    'Abbreviated transcripts; [blocked] = information not received'),20,MUTED)
    rows=[
        ('10:41',t('État initial AER736','Initial AER736 state'),
         [t('Cap 065 · 8 500 ft · 185 kt','Heading 065 · 8,500 ft · 185 kt')]),
        ('10:42','ATC → AER736',
         [t('Cap 075 · descendez 7 500 ft','Heading 075 · descend 7,500 ft')]),
        ('10:43','ATC → AER763',
         [t('Réduisez 175 kt','Reduce speed 175 kt')]),
        ('10:44','ATC ↔ AER736',
         [t('ATC : cap [masqué]','ATC: heading [blocked]'),
          t('Pilote : cap 095, AER736','Pilot: heading 095, AER736')]),
        ('10:45','ATC → AER736',
         [t('NÉGATIF, JE RÉPÈTE, CAP [masqué]',
            'NEGATIVE, I SAY AGAIN, HEADING [blocked]')]),
    ]
    for i,(time,who,lines) in enumerate(rows):
        y=263+i*62
        s.rect(55,y,1090,56,'#1c344b',radius=8)
        s.text(70,y+33,time,21,AMBER)
        s.text(190,y+33,who,21,CYAN)
        for j,line in enumerate(lines):
            s.text(470,y+(23 if len(lines)>1 else 33)+j*23,line,20,WHITE)
    s.text(65,604,t('À 10:45 : nouveau cap = ? · altitude = ? · vitesse = ?',
                    'At 10:45: new heading = ? · altitude = ? · speed = ?'),22,AMBER)


if __name__=='__main__':
    for program in ['CPL','ATPL','IR']:
        render(program,program+'_090_001',('Reconstruire la clairance','Reconstruct the clearance'),course)
        render(program,program+'_090_001_RADIO_LOG',('Journal radio : reconstruire et clarifier',
                                                    'Radio log: reconstruct and clarify'),radio_log)
