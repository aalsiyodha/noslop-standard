import unittest
from noslop import resolve, gate, plan, select

class EngineTests(unittest.TestCase):
    def setUp(self):
        self.rules = [{"id":"R","revision":1,"level":"MUST"}]
        self.good = {"R":{"status":"pass","method":"test","evidence":"test.log"}}
    def candidate(self,i,q,cell,good=True):
        return {"id":i,"quality":q,"descriptors":{"layout":cell},"findings":self.good if good else {},"probability":0.5}
    def test_inheritance(self):
        ids = [r["id"] for r in resolve(["web.dashboard","software"])]
        self.assertIn("NS-WEB-001",ids)
        self.assertEqual(len(ids),len(set(ids)))
    def test_cycle(self):
        with self.assertRaises(ValueError):
            resolve(["core"],{"core":{"extends":["core"]}},[])
    def test_unknown(self):
        self.assertFalse(gate(self.rules,{})["eligible"])
        self.assertFalse(gate(self.rules,{"R":{"status":"pass","evidence":"x","method":"self"}})["eligible"])
    def test_seed(self):
        self.assertEqual(plan({"layout":["a","b","c"]},seed=8),plan({"layout":["a","b","c"]},seed=8))
    def test_archive(self):
        cs = [self.candidate("a",.8,"x"),self.candidate("b",.9,"x"),self.candidate("c",.7,"y"),self.candidate("bad",1,"z",False)]
        out = select(cs,self.rules,"archive",seed=1,axes=["layout"])
        self.assertEqual(out["selected"],"b")
        self.assertEqual(len(out["archive"]),2)
    def test_verbalized(self):
        cs = [self.candidate("a",.8,"x"),self.candidate("b",.8,"y")]
        cs[0]["probability"]=0
        self.assertEqual(select(cs,self.rules,"verbalized",seed=1)["selected"],"b")
    def test_no_eligible(self):
        self.assertIsNone(select([self.candidate("bad",1,"x",False)],self.rules)["selected"])
