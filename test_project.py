import unittest
from risk import Risk,open_risks

class RiskTests(unittest.TestCase):
    def test_score(self):
        self.assertEqual(Risk("1","demo",4,5,"PR.AA","IT").rating,"high")
    def test_bad_input(self):
        with self.assertRaises(ValueError): Risk("1","demo",0,5,"PR.AA","IT")
    def test_closure(self):
        r=Risk("1","demo",3,3,"ID.AM","IT")
        with self.assertRaises(ValueError): r.close("")
        r.close("Synthetic review record")
        self.assertEqual(open_risks([r]),[])
    def test_order(self):
        a=Risk("1","a",1,1,"ID.AM","IT")
        b=Risk("2","b",5,5,"PR.AA","IT")
        self.assertEqual(open_risks([a,b]),[b,a])
