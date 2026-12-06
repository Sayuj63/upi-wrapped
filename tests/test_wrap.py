import unittest, sys, tempfile, subprocess
from pathlib import Path
from datetime import datetime
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'skills/upi-wrapped/scripts'))
from wrap import analyse,render,cents,load_csv
class Tests(unittest.TestCase):
    def setUp(self):
        d=datetime(2026,1,1,22);self.rows=[(d,'sent','A',1234),(d,'received','a',2000),(d,'sent','Own',10000),(d,'sent','</script><img src=x>',50)]
    def test_reconcile(self):
        x=analyse(self.rows,{'self_names':['Own']},(11284,2000));self.assertEqual(x['reconciliation'],'matched');self.assertEqual(x['selftot'],[10000,0]);self.assertEqual(len(x['contacts']),3)
    def test_mismatch(self):
        with self.assertRaises(ValueError):analyse(self.rows,{},(0,0))
    def test_escape(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/'a.html';render(analyse(self.rows,{}),p);self.assertNotIn('</script><img src=x>',p.read_text())
    def test_cents(self):
        self.assertEqual(cents('1,234.56'),123456)
        with self.assertRaises(ValueError):cents('1.001')
    def test_demo(self):
        subprocess.run([sys.executable,str(root/'demo/generate.py')],check=True)
        rows,_,_=load_csv(root/'demo/synthetic.csv');self.assertEqual(len(rows),192)
if __name__=='__main__':unittest.main()
