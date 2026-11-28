import tempfile, unittest
from datetime import date, timedelta
from pathlib import Path
from workflow.store import connect, publish, add_rule, generate_alerts, snapshot

class StoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.c=connect(Path(self.tmp.name)/'test.db')
        self.rows=[dict(id='DEMO-1',title='Teste',team='Operações',state='Em análise',due=(date.today()+timedelta(days=2)).isoformat())]
        publish(self.c,self.rows)
    def tearDown(self): self.c.close(); self.tmp.cleanup()
    def test_change_and_invalid_snapshot(self):
        with self.assertRaises(ValueError): publish(self.c,[])
        with self.assertRaises(ValueError): publish(self.c,self.rows*2)
        self.assertEqual(snapshot(self.c)['tasks'][0]['state'],'Em análise')
        self.rows[0]['state']='Em execução'; self.assertEqual(publish(self.c,self.rows)['changed'],1)
        self.assertEqual(publish(self.c,self.rows)['changed'],0)
        self.assertEqual(len(snapshot(self.c)['changes']),1)
    def test_alerts_once_per_rule(self):
        add_rule(self.c,'DEMO-1',3,'screen'); add_rule(self.c,'DEMO-1',3,'email','a@example.com'); add_rule(self.c,'DEMO-1',3,'email','b@example.com')
        self.assertEqual(generate_alerts(self.c),3); self.assertEqual(generate_alerts(self.c),0)
        self.assertEqual(sum(a['delivery']=='simulado' for a in snapshot(self.c)['alerts']),2)
    def test_skip_closed_and_future(self):
        add_rule(self.c,'DEMO-1',1,'screen'); self.assertEqual(generate_alerts(self.c),0)
        self.rows[0]['state']='Concluído'; publish(self.c,self.rows)
        add_rule(self.c,'DEMO-1',3,'screen'); self.assertEqual(generate_alerts(self.c),0)
    def test_recipient_validation(self):
        with self.assertRaises(ValueError): add_rule(self.c,'DEMO-1',3,'email','real@invalid.test')
        with self.assertRaises(ValueError): add_rule(self.c,'DEMO-1',31,'screen')
if __name__=='__main__': unittest.main()
