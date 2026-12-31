import unittest
from llm_cost.core import estimate_tokens, cost, batch_cost, load_pricing
class T(unittest.TestCase):
    def test_estimate(self): self.assertGreater(estimate_tokens("hello world this is a test"),3)
    def test_empty(self): self.assertEqual(estimate_tokens(""),0)
    def test_cost(self): self.assertAlmostEqual(cost("gpt-4o-mini",1_000_000,1_000_000),0.75)
    def test_unknown(self):
        with self.assertRaises(ValueError): cost("nope",1,1)
    def test_batch(self):
        r=batch_cost([{"input_tokens":1000,"output_tokens":500}],"gpt-4o-mini")
        self.assertEqual(r["requests"],1); self.assertGreater(r["cost_usd"],0)
if __name__=="__main__": unittest.main()
