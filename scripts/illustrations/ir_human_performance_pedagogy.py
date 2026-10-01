"""Input-only IR human-performance timelines and sensor architecture."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def timeline(s,t,en):
    rows=[('09:12', 'Vol stabilisé ; niveau et cap vérifiés.', 'Stable flight; level and heading checked.'),
          ('09:13', 'Saisie radio ; regard maintenu sur le clavier.', 'Radio entry; gaze stays on keypad.'),
          ('09:14', 'Saisie poursuivie ; pas de recoupement noté.', 'Entry continues; no cross-check recorded.'),
          ('09:15', 'Écart de niveau découvert au retour au balayage.', 'Level deviation detected when scanning resumes.')]
    for i,(time,fr,eng) in enumerate(rows):
        y=226+i*85
        s.text(70,y,time,26,AMBER)
        s.text(200,y,t(fr,eng),22,WHITE)
        s.line(70,y+24,1125,y+24,'#304961',1)
    s.text(70,589,t('Cause technique = ? · Surveillance à rétablir = ?', 'Technical cause = ? · Monitoring to restore = ?'),22,CYAN)


def sources(s,t,en):
    for x,label in [(180,'S'),(820,'T')]:
        s.rect(x,205,200,65,'#1c344b',radius=8)
        s.text(x+100,247,t('Source ','Source ')+label,26,AMBER,anchor='middle')
    for x,label,value in [(70,'A','12°'),(430,'B','12°'),(790,'C','0°')]:
        s.rect(x,392,280,120,'#1c344b',radius=8)
        s.text(x+140,433,t('Afficheur ','Display ')+label,24,WHITE,anchor='middle')
        s.text(x+140,482,t('Inclinaison : ','Bank: ')+value,24,CYAN,anchor='middle')
    s.arrow(240,270,210,392);s.arrow(320,270,570,392);s.arrow(920,270,930,392)
    s.text(65,555,t('S et T : sources distinctes ; validité non établie.', 'S and T: separate sources; validity not established.'),23,MUTED)
    s.text(65,590,t('Source correcte = ? · Vérifications requises = ?', 'Correct source = ? · Required checks = ?'),23,AMBER)


if __name__=='__main__':
    render('IR','IR_040_001_TIMELINE',('IMC : chronologie à interpréter','IMC: interpret the timeline'),timeline)
    render('IR','IR_040_001_SOURCES',('IMC : suivre les sources','IMC: trace the sources'),sources)
