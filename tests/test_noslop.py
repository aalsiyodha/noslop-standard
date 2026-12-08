import unittest
from noslop import resolve, gate, plan, select, route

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
    def test_web_route(self):
        r = route("web.design")
        ids = {x["id"] for x in r["rules"]}
        self.assertIn("skills/web/SKILL.md", r["read"])
        self.assertIn("NS-WEB-001", ids)
        self.assertIn("NS-VIS-001", ids)
        self.assertNotIn("NS-EDU-001", ids)
        self.assertNotIn("NS-BE-001", ids)
        self.assertNotIn("NS-DATA-001", ids)
        self.assertNotIn("NS-DASH-001", ids)
    def test_dashboard_and_small_fix(self):
        self.assertIn("NS-DASH-001", {x["id"] for x in route("web.dashboard")["rules"]})
        self.assertNotIn("skills/web/SKILL.md", route("web.fix")["read"])
    def test_all_routes(self):
        from noslop import load, ROOT
        for task in load(ROOT / "profiles/routes.json")["routes"]:
            r = route(task)
            self.assertTrue(r["rules"])
            for p in r["read"]:
                self.assertTrue((ROOT / p).is_file())
        self.assertEqual(route("unknown")["route"], "custom")
    def test_custom_fallback(self):
        r = route("podcast production")
        self.assertTrue(r["fallback"])
        self.assertEqual(r["requested_task"], "podcast production")
        self.assertIn("skills/custom/SKILL.md", r["read"])
        self.assertTrue(all(x["profile"] == "core" for x in r["rules"]))
        mixed = route("presentation", ["design.visual", "content.writing"])
        ids = {x["id"] for x in mixed["rules"]}
        self.assertIn("NS-VIS-001", ids)
        self.assertIn("NS-TXT-001", ids)
        self.assertNotIn("NS-WEB-001", ids)
        self.assertFalse(route("custom")["fallback"])
        with self.assertRaises(ValueError):
            route("unknown", ["nonexistent.profile"])
        with self.assertRaises(ValueError):
            route("")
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
