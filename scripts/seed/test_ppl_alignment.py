"""Regression checks for corrected teaching facts and worked examples."""
import json
import math
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
LESSONS={d['metadata']['module_id']:d for p in (ROOT/'content/fr/ppl').rglob('*.json') for d in [json.loads(p.read_text(encoding='utf-8'))]}

class PedagogyRegression(unittest.TestCase):
    def answer(self,module,index):return LESSONS[module]['questions'][index-1]['correct_answer']

    def test_corrected_legal_facts(self):
        self.assertEqual(self.answer('PPL_AIRLAW_001',1),'4 avril 1947')
        # FCL.105.A b) 10 h in command before the first passenger; FCL.210.A a) 45 h, 25 h dual;
        # FCL.110.A 3 h of solo navigation; FCL.235 c) one failed section; FCL.210.A b) LAPL to PPL, 40 h of instruction.
        self.assertEqual(self.answer('PPL_AIRLAW_002',4),'3 h de vol comme commandant de bord')
        self.assertEqual(self.answer('PPL_AIRLAW_002',6),'45 h, dont 25 h en double commande')
        self.assertEqual(self.answer('PPL_AIRLAW_002',7),'30 min de navigation en solo')
        self.assertEqual(self.answer('PPL_AIRLAW_002',8),'la section manquée, sans formation imposée')
        self.assertEqual(self.answer('PPL_AIRLAW_002',9),'9 h')
        self.assertEqual(self.answer('PPL_AIRLAW_011',1),'8 km')
        self.assertEqual(self.answer('PPL_AIRLAW_011',8),'5 km')
        for module in ['PPL_AIRLAW_002','PPL_AIRLAW_003']:
            content=' '.join(c['content']+' '+c['content_en'] for c in LESSONS[module]['concepts'])
            self.assertNotIn('20h solo',content)
            self.assertNotIn('**3 ans**',content)

    def test_worked_wind_triangle(self):
        heading=360-math.degrees(math.asin(20/100))
        speed=math.sqrt(110**2-50**2)
        self.assertAlmostEqual(heading,348.5,delta=.05)
        self.assertEqual(round(speed),98)
        self.assertEqual(self.answer('PPL_NAV_009',7),'348,5°')
        self.assertEqual(self.answer('PPL_NAV_009',8),'98 kt')
        self.assertEqual(self.answer('PPL_NAV_009',15),'8° gauche')

    def test_loading_and_envelope(self):
        # The example of the lesson: loading table, then 30 kg of fuel burnt, inside the envelope.
        masses=[600,150,60,20];arms=[1,1.2,1.5,2]
        moment=sum(m*a for m,a in zip(masses,arms));mass=sum(masses)
        self.assertEqual(mass,830);self.assertEqual(moment,910)
        remaining=(moment-30*1.5)/(mass-30)
        forward=1+(800-700)/(850-700)*.05
        self.assertTrue(forward<remaining<1.2)
        course=' '.join(c['content'] for c in LESSONS['PPL_MB_002']['concepts'])
        for arm in (moment/mass,remaining,forward):self.assertIn(f'{arm:.3f}'.replace('.',','),course)
        # The two questions use other figures, so that the lesson cannot give their answers.
        loaded=(632+150*.94+70*1.85+80*1.25+20*2.4)/(620+150+70+80+20)
        self.assertEqual(self.answer('PPL_MB_002',4),f'Environ {loaded:.3f} m'.replace('.',','))
        stopover=(1190-60*1.3-80*1.8)/(1020-60-80)
        self.assertEqual(self.answer('PPL_MB_002',12),f'Environ {stopover:.3f} m'.replace('.',','))

    def test_bank_separates_revision_and_exam(self):
        mcq=revision=0
        for d in LESSONS.values():
            self.assertTrue(d['metadata'].get('sources'))
            for q in d['questions']:
                self.assertTrue(q.get('source_references'))
                if 'exam-mcq' in q['tags']:
                    mcq+=1;self.assertEqual(len(q['options']),4)
                    self.assertIn('exam-subject:'+d['metadata']['exam_subject'],q['tags'])
                else:revision+=1;self.assertEqual(q['practice_format'],'true_false_revision')
        # 123 chapters of 15 questions or more. The 70 true/false
        # statements left are the revision part of PPL_AIRLAW_004 to 010.
        self.assertEqual((mcq,revision),(1964,70))

    def test_priority_and_airspace_scenarios(self):
        self.assertEqual(self.answer('PPL_AIRLAW_012',5),'Votre avion')
        self.assertEqual(self.answer('PPL_AIRLAW_012',14),'Rester arrêté et demander clarification')
        self.assertEqual(self.answer('PPL_AIRLAW_012',15),'Rester avant la barre et demander la clairance')
        self.assertEqual(self.answer('PPL_AIRLAW_013',4),'Des IFR')
        self.assertEqual(self.answer('PPL_AIRLAW_013',6),'Information de trafic et conseil d’évitement sur demande')
        self.assertEqual(self.answer('PPL_AIRLAW_013',14),'Un transpondeur modes A et C, ou mode S')
        for module in ['PPL_AIRLAW_012','PPL_AIRLAW_013']:
            self.assertEqual(LESSONS[module]['metadata']['reference_checked_on'],'2026-12-22')
            self.assertTrue(all(q.get('regulatory_reference') for q in LESSONS[module]['questions']))

if __name__=='__main__':unittest.main()
