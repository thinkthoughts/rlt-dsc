import unittest
from scripts.check_model import encode,decode,subsidy,leaves,bound,run,MAX

class ModelTests(unittest.TestCase):
    def test_full_model(self): self.assertEqual(run()['V2_subsidy_upper_bound_units'],26265418500000)
    def test_invalid_names(self):
        for x in (b'a'*65,b'a\0b'):
            with self.assertRaises(ValueError): encode(x)
    def test_bad_outputs(self):
        a,b=encode(b'x'*17)
        for xs in ([],[a,a],[a,b[:19]],[a,b'CF2:'+b'\0'*16],[b'CFA:'+b'a\0b'+b'\0'*13]):
            with self.assertRaises(ValueError): decode(xs)
    def test_boundary(self):
        self.assertEqual([subsidy(h) for h in (1,2,210239,210240,257322)],[23226285000000,13000000,13000000,6500000,6500000])
        for h in (0,257323):
            with self.assertRaises(ValueError): subsidy(h)
    def test_overflow(self):
        for r in (130000,520000):
            a=bound(r); self.assertLessEqual(33*r*a,MAX); self.assertGreater(33*r*(a+1),MAX)
    def test_leaf_counts(self): self.assertEqual(len(leaves(40000,520000)),64)

if __name__=='__main__': unittest.main()
