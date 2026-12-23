"""Input values of the altimetry clearance question, FR/EN. Values are fictional training inputs."""
from licence_diagrams import render
from svg_common import CYAN,AMBER,WHITE,MUTED


def clearance(s,t,en):
    s.text(65,213,t('Données de la question', 'Data of the question'),24,CYAN)
    rows=[(t('Indication lue','Observed indication'),t('3 100 ft','3,100 ft')),
          (t('Calage utilisé / QNH actuel','Setting used / current QNH'),'1022 hPa / 1010 hPa'),
          (t('Altitude de l’obstacle','Obstacle altitude'),t('2 300 ft AMSL','2,300 ft AMSL')),
          (t('Marge exigée au-dessus de l’obstacle','Clearance required above the obstacle'),'500 ft')]
    for i,(a,b) in enumerate(rows):
        y=269+61*i;s.text(65,y,a,23,MUTED);s.text(755,y,b,24,WHITE)
        s.line(65,y+19,1130,y+19,'#304961',1)
    s.text(65,522,t('Compter 27 ft/hPa','Use 27 ft/hPa'),24,AMBER)
    s.wrap(65,566,t('Température standard, aucune erreur d’instrument.', 'Standard temperature, no instrument error.'),1030,21,MUTED,line=28)


if __name__=='__main__':
    render('PPL','QUIZ_PPL_MET_002_CLEARANCE',('Altimétrie : vérifier une marge','Altimetry: check clearance'),clearance)
