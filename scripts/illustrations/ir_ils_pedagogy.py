"""Independent ILS profile inputs, without calculated intermediate heights."""
from licence_diagrams import render
from svg_common import CYAN, AMBER, WHITE, MUTED


def profile(s,t,en):
    s.text(65,212,t('Pente : 340 ft par NM horizontal','Slope: 340 ft per horizontal NM'),22,CYAN)
    s.line(170,503,1040,503,WHITE,3)
    s.line(170,470,925,280,CYAN,3)
    s.line(925,280,925,503,AMBER,2,True)
    s.line(170,470,170,503,AMBER,3)
    s.circle(925,280,7,CYAN);s.text(948,282,'P',26,WHITE)
    s.text(505,550,t('4,6 NM horizontaux au seuil','4.6 NM horizontal to threshold'),24,WHITE,anchor='middle')
    s.text(65,392,t('Au seuil : 55 ft','At threshold: 55 ft'),21,AMBER)
    s.text(65,419,t('au-dessus du seuil','above threshold'),21,AMBER)
    s.text(65,588,t('Seuil : 520 ft AMSL','Threshold: 520 ft AMSL'),23,MUTED)
    s.text(750,588,t('Altitude P = ?','P altitude = ?'),25,AMBER)
    s.text(945,400,t('h = ?','h = ?'),23,AMBER)


if __name__=='__main__':
    render('IR','IR_062_002_PROFILE',('ILS : altitude du plan de descente','ILS: altitude of the descent path'),profile)
